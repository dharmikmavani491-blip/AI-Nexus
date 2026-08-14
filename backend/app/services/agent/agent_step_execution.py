from app.models.agent.agent_state import AgentState
from app.models.execution_plan import ExecutionPlan

from app.services.agent.agent_step_service import (
    get_current_agent_step,
)
from app.services.agent.agent_state_service import (
    update_agent_state,
)
from app.services.agent.agent_state_transition import (
    transition_agent_step,
)


def execute_agent_step(
    record_id: int,
    state: AgentState,
    plan: ExecutionPlan,
) -> AgentState:
    """
    Execute the agent's current planned step and persist its result.

    Phase 12.5.9:
    - resolve the current step through agent_step_service
    - execute the resolved step
    - preserve final-step completion behavior
    - prevent completed-step re-execution
    """

    # ---------------------------------------------------------
    # Resolve the current step through the dedicated service.
    # ---------------------------------------------------------
    current_step = get_current_agent_step(
        state,
        plan,
    )

    if current_step is None:
        return state

    # ---------------------------------------------------------
    # Expected result for the current step.
    # ---------------------------------------------------------
    result = (
        f"Completed step "
        f"{current_step.step}: "
        f"{current_step.title}"
    )

    # ---------------------------------------------------------
    # Prevent re-execution of an already completed step.
    # ---------------------------------------------------------
    if state.status == "completed":
        return state
    # ---------------------------------------------------------
    # Final step.
    #
    # The state can already be at the final-step boundary,
    # so execute and persist the final step before completion.
    # ---------------------------------------------------------
    if current_step.step == state.total_steps:
        state.previous_action = result
        state.next_action = None
        state.step_result = result
        state.status = "completed"

        return update_agent_state(
            record_id,
            state,
        )

    # ---------------------------------------------------------
    # Normal step.
    # ---------------------------------------------------------
    next_action = (
        f"Execute step {current_step.step + 1}"
    )

    return transition_agent_step(
        record_id=record_id,
        previous_action=result,
        next_action=next_action,
        step_result=result,
    )