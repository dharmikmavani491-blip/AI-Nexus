from app.models.agent.agent_state import AgentState

from app.services.agent.agent_state_service import (
    get_agent_state,
    update_agent_state,
)

from app.services.agent.agent_decision_service import (
    decide_with_history,
    apply_decision_to_state,
)


def resume_agent(record_id: int) -> AgentState:
    """
    Resume an Agent from its persisted state
    and prepare it for continued execution.
    """

    # ---------------------------------------------------------
    # Retrieve persisted Agent state
    # ---------------------------------------------------------
    state = get_agent_state(record_id)

    # ---------------------------------------------------------
    # Completed agents remain completed.
    # ---------------------------------------------------------
    if state.status == "completed":
        return state

    # ---------------------------------------------------------
    # Final-step boundary.
    # ---------------------------------------------------------
    if (
        state.current_step >= state.total_steps
        and state.total_steps > 0
    ):
        state.status = "completed"

        return update_agent_state(
            record_id,
            state,
        )

    # ---------------------------------------------------------
    # Initialized agents become running.
    # ---------------------------------------------------------
    if state.status == "initialized":
        state.status = "running"

    # ---------------------------------------------------------
    # Calculate the next action from persisted state
    # and execution history.
    # ---------------------------------------------------------
    decision = decide_with_history(state)

    # ---------------------------------------------------------
    # Apply the decision.
    # ---------------------------------------------------------
    state = apply_decision_to_state(
        state,
        decision,
    )

    # ---------------------------------------------------------
    # Persist resumed state and selected action.
    # ---------------------------------------------------------
    return update_agent_state(
        record_id,
        state,
    )