from app.models.agent.agent_state import AgentState
from app.services.agent.agent_state_service import (
    get_agent_state,
    update_agent_state,
)
from app.services.agent.agent_state_manager import advance_agent_step


def transition_agent_step(
    record_id: int,
    previous_action: str,
    next_action: str | None = None,
    step_result: str | None = None,
) -> AgentState:
    """
    Advance a persisted Agent by one step and save
    the resulting state.
    """

    state = get_agent_state(record_id)

    if state.status == "completed":
        return state

    state.previous_action = previous_action
    state.next_action = next_action
    state.step_result = step_result

    state = advance_agent_step(state)

    return update_agent_state(
        record_id,
        state,
    )