from app.models.agent.agent_state import AgentState
from app.models.agent.agent_decision import AgentDecision

from app.services.agent.agent_execution_service import (
    get_execution_history_context,
    evaluate_failure_response,
    execute_current_step,
)
from app.services.agent.agent_outcome_service import (
    derive_learning_signal,
)
from app.services.agent.agent_execution_service import (
    get_execution_history_context,
    evaluate_failure_response,
    execute_current_step,
    analyze_historical_intelligence,
)
from app.services.agent.agent_model_learning_service import (
    get_learning_signal,
)

from app.services.agent.agent_model_adjustment_service import (
    apply_learning_adjustment,
)
from app.services.agent.agent_adaptive_model_service import (
    select_adaptive_model,
)
from app.models import decision


def decide_next_action(
    state: AgentState,
) -> AgentDecision:
    """
    Determine the Agent's next action from its current state.
    """

    # -------------------------------------------------
    # Completed Agent
    # -------------------------------------------------
    if state.status == "completed":
        return AgentDecision(
            agent_state_id=state.agent_state_id,
            next_action=None,
            recommended_model=state.recommended_model,
            confidence=100,
            reason="Agent execution is already completed.",
            estimated_cost=state.estimated_cost,
            estimated_speed=state.estimated_speed,
        )

    # -------------------------------------------------
    # Failed Agent
    # -------------------------------------------------
    if state.status == "failed":
        return AgentDecision(
            agent_state_id=state.agent_state_id,
            next_action=None,
            recommended_model=state.recommended_model,
            confidence=100,
            reason=(
                "Agent execution has failed "
                "and requires recovery."
            ),
            estimated_cost=state.estimated_cost,
            estimated_speed=state.estimated_speed,
            should_retry=False,
            should_escalate=True,
        )

    # -------------------------------------------------
    # Existing next action
    # -------------------------------------------------
    if state.next_action:
        return AgentDecision(
            agent_state_id=state.agent_state_id,
            next_action=state.next_action,
            recommended_model=state.recommended_model,
            confidence=90,
            reason=(
                "Continue with the Agent's "
                "planned next action."
            ),
            estimated_cost=state.estimated_cost,
            estimated_speed=state.estimated_speed,
        )

    # -------------------------------------------------
    # Remaining execution steps
    # -------------------------------------------------
    if state.current_step < state.total_steps:
        return AgentDecision(
            agent_state_id=state.agent_state_id,
            next_action=(
                f"Execute step {state.current_step + 1}"
            ),
            recommended_model=state.recommended_model,
            confidence=80,
            reason=(
                "The Agent has remaining "
                "execution steps."
            ),
            estimated_cost=state.estimated_cost,
            estimated_speed=state.estimated_speed,
        )

    # -------------------------------------------------
    # No work remaining
    # -------------------------------------------------
    return AgentDecision(
        agent_state_id=state.agent_state_id,
        next_action=None,
        recommended_model=state.recommended_model,
        confidence=100,
        reason="No execution steps remain.",
        estimated_cost=state.estimated_cost,
        estimated_speed=state.estimated_speed,
    )


def apply_decision_to_state(
    state: AgentState,
    decision: AgentDecision,
) -> AgentState:
    """
    Apply an AgentDecision to the current AgentState.
    """

    state.next_action = decision.next_action
    state.recommended_model = decision.recommended_model
    state.decision_confidence = decision.confidence
    state.decision_reason = decision.reason
    state.estimated_cost = decision.estimated_cost
    state.estimated_speed = decision.estimated_speed

    return state


def decide_with_history(
    state: AgentState,
) -> AgentDecision:
    """
    Make a history-aware decision using the Agent's
    persisted execution history.
    """

    # -------------------------------------------------
    # Unsaved Agent
    # -------------------------------------------------
    if state.agent_state_id is None:
        return decide_next_action(state)

    # -------------------------------------------------
    # Retrieve execution history
    # -------------------------------------------------
    history = get_execution_history_context(
        state.agent_state_id
    )
    historical_intelligence = analyze_historical_intelligence(
    state.agent_state_id
)
    learning_signal = derive_learning_signal(history)

    # -------------------------------------------------
    # Failure-aware decision
    # -------------------------------------------------
    if history.failed_steps > 0:
        failure_response = evaluate_failure_response(
            state.agent_state_id
        )

        # -------------------------------------------------
        # Repeated failure -> escalation
        # -------------------------------------------------
        if failure_response.should_escalate:
            return AgentDecision(
                agent_state_id=state.agent_state_id,
                next_action=None,
                recommended_model=state.recommended_model,
                confidence=100,
                reason=failure_response.reason,
                estimated_cost=state.estimated_cost,
                estimated_speed=state.estimated_speed,
                should_retry=False,
                should_escalate=True,
            )

        # -------------------------------------------------
        # Single failure -> retry
        # -------------------------------------------------
        if failure_response.should_retry:
            return AgentDecision(
                agent_state_id=state.agent_state_id,
                next_action=(
                    f"Retry step {state.current_step + 1}"
                ),
                recommended_model=state.recommended_model,
                confidence=70,
                reason=failure_response.reason,
                estimated_cost=state.estimated_cost,
                estimated_speed=state.estimated_speed,
                should_retry=True,
                should_escalate=False,
            )

    # -------------------------------------------------
    # Previous execution succeeded
    # -------------------------------------------------
    if history.previous_status == "success":
        decision = decide_next_action(state)

    if historical_intelligence.historical_reliability == "low":
        decision.reason = (
            "Previous execution succeeded, but historical reliability "
            "is low. Continue cautiously and monitor future failures."
        )

    elif historical_intelligence.historical_reliability == "medium":
        decision.reason = (
            "Previous execution succeeded. Historical reliability is "
            "medium, so continue while monitoring execution results."
        )

    else:
        decision.reason = (
            "Previous execution succeeded and historical reliability "
            "is high. Continue with the next planned action."
        )

    decision = decide_next_action(state)

    return apply_adaptive_model_selection(
    state,
    decision,
    history=None,
)

    # -------------------------------------------------
    # Previous execution failed
    #
    # This is retained as a defensive recovery path.
    # Normally the failure-aware block above handles it.
    # -------------------------------------------------
    if history.previous_status == "failed":
        failure_response = evaluate_failure_response(
            state.agent_state_id
        )

        if failure_response.should_escalate:
            return AgentDecision(
                agent_state_id=state.agent_state_id,
                next_action=None,
                recommended_model=state.recommended_model,
                confidence=100,
                reason=failure_response.reason,
                estimated_cost=state.estimated_cost,
                estimated_speed=state.estimated_speed,
                should_retry=False,
                should_escalate=True,
            )

        if failure_response.should_retry:
            return AgentDecision(
                agent_state_id=state.agent_state_id,
                next_action=(
                    f"Retry step {state.current_step + 1}"
                ),
                recommended_model=state.recommended_model,
                confidence=70,
                reason=(
                    "Previous execution failed. "
                    "Retry is allowed because no repeated "
                    "failure pattern was detected."
                ),
                estimated_cost=state.estimated_cost,
                estimated_speed=state.estimated_speed,
                should_retry=True,
                should_escalate=False,
            )

    # -------------------------------------------------
    # No previous result / normal fallback
    # -------------------------------------------------
    return apply_learning_to_decision(
    state,
    decide_next_action(state),
)

def apply_adaptive_model_selection(
    state: AgentState,
    decision: AgentDecision,
    history=None,
) -> AgentDecision:
    """
    Apply the unified adaptive model-selection system
    to a normal Agent decision.
    """

    if not state.category:
        return decision

    routing = select_adaptive_model(
        category=state.category,
        difficulty=state.difficulty,
        history=history,
    )

    best_model = routing.get("best_model")

    if not best_model:
        return decision

    selected_model = best_model.get("name")

    if not selected_model:
        return decision

    decision.recommended_model = selected_model

    # -------------------------------------------------
    # Keep confidence within the valid range.
    # -------------------------------------------------
    decision.confidence = max(
        0,
        min(
            int(best_model.get(
                "score",
                decision.confidence or 0,
            )),
            100,
        ),
    )

    learning_signal = routing.get(
        "learning_signal"
    )

    if learning_signal:
        decision.reason = (
            f"{decision.reason} "
            f"Adaptive model selection used a "
            f"{learning_signal} historical learning signal."
        )
    else:
        decision.reason = (
            f"{decision.reason} "
            f"Adaptive model selection used the base "
            f"routing result."
        )

    return decision
def apply_learning_to_decision(
    state: AgentState,
    decision: AgentDecision,
) -> AgentDecision:
    """
    Apply historical execution learning to the Agent's
    current model recommendation.

    The existing decision remains authoritative when
    there is no useful learning history.
    """

    if state.agent_state_id is None:
        return decision

    history = get_execution_history_context(
        state.agent_state_id
    )

    learning_signal = get_learning_signal(
        history
    )

    if learning_signal is None:
        return decision

    # -------------------------------------------------
    # The Agent currently has only one recommended
    # model. Build a minimal ranking from it.
    #
    # The actual base routing system remains unchanged.
    # -------------------------------------------------
    if not decision.recommended_model:
        return decision

    ranking = [
        {
            "name": decision.recommended_model,
            "score": decision.confidence,
        }
    ]

    adjusted_ranking = apply_learning_adjustment(
        ranking,
        learning_signal,
    )

    if not adjusted_ranking:
        return decision

    selected_model = adjusted_ranking[0]

    decision.recommended_model = selected_model["name"]

    adjustment = selected_model.get(
        "learning_adjustment",
        0,
    )

    # -------------------------------------------------
    # Preserve the original confidence when learning
    # did not modify the recommendation.
    # -------------------------------------------------
    if adjustment != 0:
        decision.confidence = max(
            min(
                selected_model.get(
                    "score",
                    decision.confidence,
                ),
                100,
            ),
            0,
        )

        decision.reason = (
            f"{decision.reason} "
            f"Historical execution learning was applied "
            f"with a {learning_signal} signal."
        )

    return decision

def apply_history_decision_to_state(
    state: AgentState,
) -> AgentState:
    """
    Calculate a history-aware decision and apply it
    directly to the Agent state.
    """

    decision = decide_with_history(state)

    return apply_decision_to_state(
        state,
        decision,
    )


def execute_decision(
    state: AgentState,
    execution_steps: list,
    record_id: int | None = None,
) -> AgentState:
    """
    Execute the currently selected Agent decision.
    """

    decision = decide_with_history(state)

    # -------------------------------------------------
    # Escalation required
    # -------------------------------------------------
    if decision.should_escalate:
        return apply_decision_to_state(
            state,
            decision,
        )

    # -------------------------------------------------
    # No action remains
    # -------------------------------------------------
    if decision.next_action is None:
        return apply_decision_to_state(
            state,
            decision,
        )

    # -------------------------------------------------
    # Apply decision to state
    # -------------------------------------------------
    state = apply_decision_to_state(
        state,
        decision,
    )

    # -------------------------------------------------
    # Retry recovery
    #
    # A failed step must be returned to running state
    # before executing the same step again.
    # -------------------------------------------------
    if decision.should_retry:
        state.status = "running"

    # -------------------------------------------------
    # Execute current step
    # -------------------------------------------------
    return execute_current_step(
        state,
        execution_steps,
    )


def execute_agent_loop(
    state: AgentState,
    execution_steps: list,
    record_id: int | None = None,
) -> AgentState:
    """
    Execute the Agent step-by-step until completion,
    escalation, or no action remains.
    """

    while True:
        decision = decide_with_history(state)

        # -------------------------------------------------
        # Escalation
        # -------------------------------------------------
        if decision.should_escalate:
            state = apply_decision_to_state(
                state,
                decision,
            )
            break

        # -------------------------------------------------
        # No action remains
        # -------------------------------------------------
        if decision.next_action is None:
            state = apply_decision_to_state(
                state,
                decision,
            )
            break

        # -------------------------------------------------
        # Execute selected decision
        # -------------------------------------------------
        state = execute_decision(
            state,
            execution_steps,
            record_id,
        )

        # -------------------------------------------------
        # Stop when Agent completes
        # -------------------------------------------------
        if state.status == "completed":
            break

    return state