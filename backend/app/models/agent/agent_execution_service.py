from datetime import datetime
from typing import Optional

from app.models.agent.agent_execution_step import AgentExecutionStep
from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.models.agent.agent_failure_response import AgentFailureResponse
from app.models.agent.agent_history_context import AgentHistoryContext
from app.models.agent.agent_historical_intelligence import (
    AgentHistoricalIntelligence,
)

from app.database.database import SessionLocal
from app.database.models import AgentExecutionResultRecord


# =========================================================
# CURRENT EXECUTION STEP
# =========================================================

def get_current_execution_step(
    state: AgentState,
    execution_steps: list,
) -> AgentExecutionStep:
    """
    Return the currently active execution step.

    AgentState.current_step is zero-based.
    AgentExecutionStep.step_number is one-based.
    """

    if state.status == "completed":
        raise ValueError(
            "Cannot execute a step for a completed Agent."
        )

    if state.current_step < 0:
        raise ValueError(
            "Agent current_step cannot be negative."
        )

    if state.current_step >= state.total_steps:
        raise ValueError(
            "Agent has no remaining execution steps."
        )

    if state.current_step >= len(execution_steps):
        raise ValueError(
            "Agent current_step does not match the execution plan."
        )

    step = execution_steps[state.current_step]

    return AgentExecutionStep(
        step_number=state.current_step + 1,
        title=step.title,
        description=step.description,
    )


# =========================================================
# CREATE EXECUTION RESULT
# =========================================================

def create_execution_result(
    state: AgentState,
    step: AgentExecutionStep,
) -> AgentExecutionResult:
    """
    Create a structured execution result for the
    current Agent step.
    """

    return AgentExecutionResult(
        step_number=step.step_number,
        status="success",
        result=(
            f"Executed step {step.step_number}: "
            f"{step.title} - {step.description}"
        ),
        error=None,
        execution_time_ms=0.0,
        completed_at=datetime.utcnow().isoformat(),
    )


# =========================================================
# SAVE EXECUTION RESULT
# =========================================================

def save_execution_result(
    agent_state_id: int,
    execution_result: AgentExecutionResult,
) -> AgentExecutionResultRecord:
    """
    Persist an Agent execution result to the database.
    """

    db = SessionLocal()

    try:
        record = AgentExecutionResultRecord(
            agent_state_id=agent_state_id,
            step_number=execution_result.step_number,
            status=execution_result.status,
            result=execution_result.result,
            error=execution_result.error,
            execution_time_ms=execution_result.execution_time_ms,
            completed_at=execution_result.completed_at,
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return record

    finally:
        db.close()


# =========================================================
# EXECUTE CURRENT STEP
# =========================================================

def execute_current_step(
    state: AgentState,
    execution_steps: list,
) -> AgentState:
    """
    Execute the Agent's current execution step.

    Responsibilities:
    - validate current step
    - create structured execution result
    - persist execution result
    - update Agent state
    - advance current_step
    - determine next action
    - mark Agent completed after final step
    """

    if state.status == "completed":
        return state

    step = get_current_execution_step(
        state,
        execution_steps,
    )

    # -----------------------------------------------------
    # Create structured execution result
    # -----------------------------------------------------

    execution_result = create_execution_result(
        state,
        step,
    )

    # -----------------------------------------------------
    # Persist execution result
    # -----------------------------------------------------

    if state.agent_state_id is None:
        raise ValueError(
            "Agent state must have a persisted agent_state_id."
        )

    save_execution_result(
        state.agent_state_id,
        execution_result,
    )

    # -----------------------------------------------------
    # Store result information in AgentState
    # -----------------------------------------------------

    state.previous_action = step.title

    state.step_result = execution_result.result

    # -----------------------------------------------------
    # Advance execution state
    # -----------------------------------------------------

    state.current_step += 1

    # -----------------------------------------------------
    # Determine next action
    # -----------------------------------------------------

    if state.current_step < state.total_steps:
        next_step = execution_steps[state.current_step]

        state.next_action = next_step.title
        state.status = "running"

    else:
        state.next_action = None
        state.status = "completed"

    return state


# =========================================================
# GET SINGLE EXECUTION RESULT
# =========================================================

def get_execution_result(
    result_id: int,
) -> AgentExecutionResult:
    """
    Retrieve a persisted Agent execution result by ID.
    """

    db = SessionLocal()

    try:
        record = (
            db.query(AgentExecutionResultRecord)
            .filter(
                AgentExecutionResultRecord.id == result_id
            )
            .first()
        )

        if record is None:
            raise ValueError(
                f"Agent execution result with id {result_id} not found"
            )

        return AgentExecutionResult(
            step_number=record.step_number,
            status=record.status,
            result=record.result,
            error=record.error,
            execution_time_ms=record.execution_time_ms,
            completed_at=record.completed_at,
        )

    finally:
        db.close()


# =========================================================
# GET ALL EXECUTION RESULTS
# =========================================================

def get_execution_results(
    agent_state_id: int,
) -> list[AgentExecutionResult]:
    """
    Retrieve all persisted execution results
    for a specific Agent state.
    """

    db = SessionLocal()

    try:
        records = (
            db.query(AgentExecutionResultRecord)
            .filter(
                AgentExecutionResultRecord.agent_state_id
                == agent_state_id
            )
            .order_by(
                AgentExecutionResultRecord.step_number.asc()
            )
            .all()
        )

        return [
            AgentExecutionResult(
                step_number=record.step_number,
                status=record.status,
                result=record.result,
                error=record.error,
                execution_time_ms=record.execution_time_ms,
                completed_at=record.completed_at,
            )
            for record in records
        ]

    finally:
        db.close()


# =========================================================
# VALIDATE EXECUTION HISTORY
# =========================================================

def validate_execution_history(
    agent_state_id: int,
) -> bool:
    """
    Validate persisted execution history.
    """

    db = SessionLocal()

    try:
        records = (
            db.query(AgentExecutionResultRecord)
            .filter(
                AgentExecutionResultRecord.agent_state_id
                == agent_state_id
            )
            .order_by(
                AgentExecutionResultRecord.step_number.asc()
            )
            .all()
        )

        # Empty history is valid.
        if not records:
            return True

        step_numbers = [
            record.step_number
            for record in records
        ]

        # Step numbers must be positive.
        if any(
            step_number <= 0
            for step_number in step_numbers
        ):
            raise ValueError(
                "Execution history contains an invalid "
                "step number."
            )

        # Duplicate steps are invalid.
        if len(step_numbers) != len(set(step_numbers)):
            raise ValueError(
                "Execution history contains duplicate "
                "step numbers."
            )

        # Steps must be contiguous.
        expected_steps = list(
            range(1, len(step_numbers) + 1)
        )

        if step_numbers != expected_steps:
            raise ValueError(
                "Execution history contains missing "
                "or non-contiguous steps."
            )

        # Validate status.
        valid_statuses = {
            "success",
            "failed",
        }

        for record in records:
            if record.status not in valid_statuses:
                raise ValueError(
                    f"Invalid execution result status: "
                    f"{record.status}"
                )

        return True

    finally:
        db.close()


# =========================================================
# VALIDATE HISTORY AGAINST AGENT STATE
# =========================================================

def validate_execution_history_against_state(
    agent_state_id: int,
) -> bool:
    """
    Validate persisted execution history against
    the persisted Agent state.
    """

    db = SessionLocal()

    try:
        from app.database.models import AgentStateRecord

        state_record = (
            db.query(AgentStateRecord)
            .filter(
                AgentStateRecord.id == agent_state_id
            )
            .first()
        )

        if state_record is None:
            raise ValueError(
                f"Agent state with id {agent_state_id} not found"
            )

        records = (
            db.query(AgentExecutionResultRecord)
            .filter(
                AgentExecutionResultRecord.agent_state_id
                == agent_state_id
            )
            .order_by(
                AgentExecutionResultRecord.step_number.asc()
            )
            .all()
        )

        validate_execution_history(
            agent_state_id
        )

        # -------------------------------------------------
        # Empty history
        # -------------------------------------------------

        if not records:
            if state_record.current_step != 0:
                raise ValueError(
                    "Agent state indicates executed steps "
                    "but execution history is empty."
                )

            return True

        # -------------------------------------------------
        # History count
        # -------------------------------------------------

        history_count = len(records)

        if history_count != state_record.current_step:
            raise ValueError(
                "Execution history count does not match "
                "Agent current_step."
            )

        # -------------------------------------------------
        # Last step
        # -------------------------------------------------

        last_step = records[-1].step_number

        if last_step != state_record.current_step:
            raise ValueError(
                "Last execution step does not match "
                "Agent current_step."
            )

        # -------------------------------------------------
        # Total steps
        # -------------------------------------------------

        if (
            state_record.total_steps
            < state_record.current_step
        ):
            raise ValueError(
                "Agent current_step exceeds total_steps."
            )

        # -------------------------------------------------
        # Agent status
        # -------------------------------------------------

        if state_record.status == "completed":

            if (
                state_record.current_step
                != state_record.total_steps
            ):
                raise ValueError(
                    "Completed Agent does not have all "
                    "execution steps completed."
                )

        elif state_record.status == "running":

            if (
                state_record.current_step
                >= state_record.total_steps
            ):
                raise ValueError(
                    "Running Agent has no remaining steps."
                )

        return True

    finally:
        db.close()


# =========================================================
# GET VALIDATED EXECUTION HISTORY
# =========================================================

def get_validated_execution_history(
    agent_state_id: int,
) -> list[AgentExecutionResult]:
    """
    Retrieve and validate the complete execution history.
    """

    validate_execution_history(
        agent_state_id
    )

    return get_execution_results(
        agent_state_id
    )


# =========================================================
# GET EXECUTION HISTORY CONTEXT
# =========================================================

def get_execution_history_context(
    agent_state_id: int,
) -> AgentHistoryContext:
    """
    Build structured intelligence context from
    persisted execution history.
    """

    results = get_validated_execution_history(
        agent_state_id
    )

    # -----------------------------------------------------
    # Empty history
    # -----------------------------------------------------

    if not results:
        return AgentHistoryContext(
            agent_state_id=agent_state_id,
            total_results=0,
            completed_steps=0,
            failed_steps=0,
            last_step_number=None,
            last_status=None,
            last_result=None,
            previous_step_number=None,
            previous_status=None,
            previous_result=None,
            previous_error=None,
            previous_execution_time_ms=None,
            previous_completed_at=None,
            failure_count=0,
            consecutive_failures=0,
            has_failure_pattern=False,
        )

    # -----------------------------------------------------
    # Statistics
    # -----------------------------------------------------

    completed_steps = sum(
        1
        for result in results
        if result.status == "success"
    )

    failed_steps = sum(
        1
        for result in results
        if result.status == "failed"
    )

    # -----------------------------------------------------
    # Last execution
    # -----------------------------------------------------

    last_result = results[-1]

    # -----------------------------------------------------
    # Consecutive failure calculation
    # -----------------------------------------------------

    consecutive_failures = 0

    for result in reversed(results):

        if result.status == "failed":
            consecutive_failures += 1
        else:
            break

    failure_count = failed_steps

    has_failure_pattern = (
        consecutive_failures >= 2
    )

    return AgentHistoryContext(
        agent_state_id=agent_state_id,

        total_results=len(results),

        completed_steps=completed_steps,

        failed_steps=failed_steps,

        last_step_number=last_result.step_number,

        last_status=last_result.status,

        last_result=last_result.result,

        previous_step_number=last_result.step_number,

        previous_status=last_result.status,

        previous_result=last_result.result,

        previous_error=last_result.error,

        previous_execution_time_ms=(
            last_result.execution_time_ms
        ),

        previous_completed_at=(
            last_result.completed_at
        ),

        failure_count=failure_count,

        consecutive_failures=consecutive_failures,

        has_failure_pattern=has_failure_pattern,
    )


# =========================================================
# AGENT HISTORY CONTEXT
# =========================================================

def get_agent_history_context(
    state: AgentState,
) -> AgentHistoryContext:
    """
    Build execution-history context directly from AgentState.
    """

    if state.agent_state_id is None:
        raise ValueError(
            "Agent state must have a persisted agent_state_id."
        )

    return get_execution_history_context(
        state.agent_state_id
    )


# =========================================================
# PREVIOUS EXECUTION RESULT
# =========================================================

def get_previous_execution_result(
    agent_state_id: int,
) -> Optional[AgentExecutionResult]:
    """
    Retrieve the most recent validated execution result.

    Returns None when there is no execution history.
    """

    results = get_validated_execution_history(
        agent_state_id
    )

    if not results:
        return None

    previous_result = results[-1]

    if previous_result.step_number <= 0:
        raise ValueError(
            "Previous execution result has an invalid step number."
        )

    if previous_result.status not in {
        "success",
        "failed",
    }:
        raise ValueError(
            "Previous execution result has an invalid status."
        )

    return previous_result


# =========================================================
# FAILURE PATTERN DETECTION
# =========================================================

def detect_failure_pattern(
    agent_state_id: int,
) -> AgentHistoryContext:
    """
    Detect failure patterns in persisted execution history.
    """

    results = get_validated_execution_history(
        agent_state_id
    )

    failure_count = sum(
        1
        for result in results
        if result.status == "failed"
    )

    max_consecutive_failures = 0
    current_consecutive_failures = 0

    for result in results:

        if result.status == "failed":

            current_consecutive_failures += 1

            if (
                current_consecutive_failures
                > max_consecutive_failures
            ):
                max_consecutive_failures = (
                    current_consecutive_failures
                )

        else:
            current_consecutive_failures = 0

    return AgentHistoryContext(
        agent_state_id=agent_state_id,

        total_results=len(results),

        completed_steps=sum(
            1
            for result in results
            if result.status == "success"
        ),

        failed_steps=failure_count,

        failure_count=failure_count,

        consecutive_failures=(
            max_consecutive_failures
        ),

        has_failure_pattern=(
            max_consecutive_failures >= 2
        ),
    )


# =========================================================
# FAILURE RESPONSE
# =========================================================

def evaluate_failure_response(
    agent_state_id: int,
) -> AgentFailureResponse:
    """
    Determine the Agent response to the current
    failure pattern.
    """

    pattern = detect_failure_pattern(
        agent_state_id
    )

    if pattern.failure_count == 0:

        return AgentFailureResponse(
            agent_state_id=agent_state_id,
            failure_count=0,
            consecutive_failures=0,
            should_retry=False,
            should_escalate=False,
            reason="No execution failures detected.",
        )

    if pattern.consecutive_failures >= 2:

        return AgentFailureResponse(
            agent_state_id=agent_state_id,
            failure_count=pattern.failure_count,
            consecutive_failures=(
                pattern.consecutive_failures
            ),
            should_retry=False,
            should_escalate=True,
            reason=(
                "Repeated consecutive execution "
                "failures detected."
            ),
        )

    return AgentFailureResponse(
        agent_state_id=agent_state_id,
        failure_count=pattern.failure_count,
        consecutive_failures=(
            pattern.consecutive_failures
        ),
        should_retry=True,
        should_escalate=False,
        reason=(
            "Failure detected, but no repeated "
            "failure pattern."
        ),
    )


# =========================================================
# PHASE 25.1
# HISTORICAL INTELLIGENCE
# =========================================================

def analyze_historical_intelligence(
    agent_state_id: int,
) -> AgentHistoricalIntelligence:
    """
    Analyze persisted execution history and produce
    a high-level historical intelligence signal.

    This function does not modify AgentState.
    It only analyzes historical execution outcomes.
    """

    history = get_execution_history_context(
        agent_state_id
    )

    total_results = history.total_results

    successful_results = history.completed_steps

    failed_results = history.failed_steps

    # -----------------------------------------------------
    # No historical data
    # -----------------------------------------------------

    if total_results == 0:

        return AgentHistoricalIntelligence(
            agent_state_id=agent_state_id,
            total_results=0,
            successful_results=0,
            failed_results=0,
            success_rate=0.0,
            historical_reliability="unknown",
            recommendation=(
                "No historical execution data is available."
            ),
        )

    # -----------------------------------------------------
    # Calculate success rate
    # -----------------------------------------------------

    success_rate = (
        successful_results / total_results
    ) * 100

    # -----------------------------------------------------
    # Determine historical reliability
    # -----------------------------------------------------

    if failed_results == 0:

        historical_reliability = "high"

        recommendation = (
            "Historical execution is consistently successful. "
            "Continue with the normal execution strategy."
        )

    elif success_rate >= 80:

        historical_reliability = "high"

        recommendation = (
            "Historical execution is mostly successful. "
            "Continue normally while monitoring failures."
        )

    elif success_rate >= 50:

        historical_reliability = "medium"

        recommendation = (
            "Historical execution shows mixed results. "
            "Use additional caution during future decisions."
        )

    else:

        historical_reliability = "low"

        recommendation = (
            "Historical execution shows frequent failures. "
            "Future decisions should favor recovery or escalation."
        )

    # -----------------------------------------------------
    # Return intelligence
    # -----------------------------------------------------

    return AgentHistoricalIntelligence(
        agent_state_id=agent_state_id,

        total_results=total_results,

        successful_results=successful_results,

        failed_results=failed_results,

        success_rate=round(
            success_rate,
            2,
        ),

        historical_reliability=(
            historical_reliability
        ),

        recommendation=recommendation,
    )