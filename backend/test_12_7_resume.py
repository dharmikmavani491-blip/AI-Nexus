from app.services.agent.agent_state_service import (
    save_agent_state,
    get_agent_state,
    update_agent_state,
)

from app.services.agent.agent_execution_service import (
    execute_current_step,
)

from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep


steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze the task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Design",
        description="Plan the solution",
    ),
    AgentExecutionStep(
        step_number=3,
        title="Implement",
        description="Write the code",
    ),
    AgentExecutionStep(
        step_number=4,
        title="Test",
        description="Test the solution",
    ),
    AgentExecutionStep(
        step_number=5,
        title="Review",
        description="Review the result",
    ),
]


# ---------------------------------------------------------
# 1. Create interrupted Agent
# ---------------------------------------------------------

state = AgentState(
    task="12.7 resume persistence test",
    status="running",
    current_step=0,
    total_steps=5,
)

state = execute_current_step(state, steps)

record = save_agent_state(state)

print("CREATED ID:", record.id)
print("SAVED STEP:", state.current_step)
print("SAVED STATUS:", state.status)


# ---------------------------------------------------------
# 2. Simulate Agent restart
# ---------------------------------------------------------

resumed = get_agent_state(record.id)

print("RESUMED STEP:", resumed.current_step)
print("RESUMED STATUS:", resumed.status)
print("RESUMED PREVIOUS:", resumed.previous_action)
print("RESUMED NEXT:", resumed.next_action)


# ---------------------------------------------------------
# 3. Continue execution
# ---------------------------------------------------------

resumed = execute_current_step(resumed, steps)

resumed = update_agent_state(
    record.id,
    resumed,
)

print("AFTER RESUME STEP:", resumed.current_step)
print("AFTER RESUME STATUS:", resumed.status)
print("AFTER RESUME PREVIOUS:", resumed.previous_action)
print("AFTER RESUME NEXT:", resumed.next_action)


# ---------------------------------------------------------
# 4. Verify persisted state again
# ---------------------------------------------------------

final_state = get_agent_state(record.id)

print("FINAL DB STEP:", final_state.current_step)
print("FINAL DB STATUS:", final_state.status)
print("FINAL DB PREVIOUS:", final_state.previous_action)
print("FINAL DB NEXT:", final_state.next_action)