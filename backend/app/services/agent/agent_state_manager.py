from app.models.agent.agent_state import AgentState


def start_agent(state: AgentState) -> AgentState:
    """Move a planned agent into the running state."""
    if state.status == "completed":
        return state

    state.status = "running"
    return state
def advance_agent_step(state: AgentState) -> AgentState:
    """Advance the agent by one execution step."""
    if state.current_step < state.total_steps:
        state.current_step += 1

    if state.current_step >= state.total_steps and state.total_steps > 0:
        state.status = "completed"

    return state
