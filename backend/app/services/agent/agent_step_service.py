from app.models.agent.agent_state import AgentState
from app.models.execution_plan import ExecutionPlan
from app.models.execution_step import ExecutionStep


def get_current_agent_step(
    state: AgentState,
    plan: ExecutionPlan,
) -> ExecutionStep | None:
    """Return the execution-plan step matching the agent's current step."""

    if state.status == "completed":
        return None

    if state.current_step <= 0:
        return None

    return next(
        (
            step
            for step in plan.steps
            if step.step == state.current_step
        ),
        None,
    )