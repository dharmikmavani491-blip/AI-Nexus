from app.database.database import SessionLocal
from app.database.models import AgentStateRecord
from app.models.agent.agent_state import AgentState


def save_agent_state(state: AgentState) -> AgentStateRecord:
    """Persist the current Agent state to the database."""

    db = SessionLocal()

    try:
        record = AgentStateRecord(
            task=state.task,
            status=state.status,
            category=state.category,
            domain=state.domain,
            difficulty=state.difficulty,
            current_step=state.current_step,
            total_steps=state.total_steps,
            previous_action=state.previous_action,
            next_action=state.next_action,
            step_result=state.step_result,

            recommended_model=state.recommended_model,
            decision_confidence=state.decision_confidence,
            decision_reason=state.decision_reason,
            estimated_cost=state.estimated_cost,
            estimated_speed=state.estimated_speed,
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        state.agent_state_id = record.id

        return record

    finally:
        db.close()


def get_agent_state(record_id: int) -> AgentState:
    """Retrieve a persisted Agent state by database ID."""

    db = SessionLocal()

    try:
        record = (
            db.query(AgentStateRecord)
            .filter(AgentStateRecord.id == record_id)
            .first()
        )

        if record is None:
            raise ValueError(
                f"Agent state with id {record_id} not found"
            )

        return AgentState(
            task=record.task,
            status=record.status,
            category=record.category,
            domain=record.domain,
            difficulty=record.difficulty,
            current_step=record.current_step,
            total_steps=record.total_steps,
            previous_action=record.previous_action,
            next_action=record.next_action,
            step_result=record.step_result,
	    agent_state_id=record.id,

            # -------------------------------------------------
            # Agent decision information
            # -------------------------------------------------
            recommended_model=record.recommended_model,
            decision_confidence=record.decision_confidence,
            decision_reason=record.decision_reason,
            estimated_cost=record.estimated_cost,
            estimated_speed=record.estimated_speed,
        )

    finally:
        db.close()


def update_agent_state(
    record_id: int,
    state: AgentState,
) -> AgentState:
    """Update an existing persisted Agent state."""

    db = SessionLocal()

    try:
        record = (
            db.query(AgentStateRecord)
            .filter(AgentStateRecord.id == record_id)
            .first()
        )

        if record is None:
            raise ValueError(
                f"Agent state with id {record_id} not found"
            )

        # -----------------------------------------------------
        # Core agent state
        # -----------------------------------------------------
        record.task = state.task
        record.status = state.status
        record.category = state.category
        record.domain = state.domain
        record.difficulty = state.difficulty

        record.current_step = state.current_step
        record.total_steps = state.total_steps

        record.previous_action = state.previous_action
        record.next_action = state.next_action
        record.step_result = state.step_result

        # -----------------------------------------------------
        # Agent decision information
        #
        # IMPORTANT:
        # These fields MUST be persisted during state updates.
        # -----------------------------------------------------
        record.recommended_model = state.recommended_model
        record.decision_confidence = state.decision_confidence
        record.decision_reason = state.decision_reason
        record.estimated_cost = state.estimated_cost
        record.estimated_speed = state.estimated_speed

        # -----------------------------------------------------
        # Commit updated state
        # -----------------------------------------------------
        db.commit()
        db.refresh(record)

        # -----------------------------------------------------
        # Return the actual persisted database state
        # -----------------------------------------------------
        return AgentState(
    task=record.task,
    status=record.status,
    category=record.category,
    domain=record.domain,
    difficulty=record.difficulty,
    current_step=record.current_step,
    total_steps=record.total_steps,
    previous_action=record.previous_action,
    next_action=record.next_action,
    step_result=record.step_result,

    agent_state_id=record.id,

    recommended_model=record.recommended_model,
    decision_confidence=record.decision_confidence,
    decision_reason=record.decision_reason,
    estimated_cost=record.estimated_cost,
    estimated_speed=record.estimated_speed,
)

    finally:
        db.close()