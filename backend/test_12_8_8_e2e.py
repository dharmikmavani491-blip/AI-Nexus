from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import (
    save_agent_state,
    get_agent_state,
    update_agent_state,
)

from app.services.agent.agent_execution_service import (
    execute_current_step,
    create_execution_result,
    save_execution_result,
    get_execution_result,
)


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


print("CREATE")

state = AgentState(
    task="12.8.8 full execution result E2E",
    status="running",
    current_step=0,
    total_steps=5,
)

record = save_agent_state(state)

print("AGENT ID:", record.id)
print("STEP:", state.current_step)
print("STATUS:", state.status)


print("STEP 1")

state = get_agent_state(record.id)

step = steps[state.current_step]

result = create_execution_result(
    state,
    step,
)

saved_result = save_execution_result(
    record.id,
    result,
)

state = execute_current_step(
    state,
    steps,
)

state = update_agent_state(
    record.id,
    state,
)

print("STEP:", state.current_step)
print("STATUS:", state.status)
print("RESULT ID:", saved_result.id)


print("STEP 2")

state = get_agent_state(record.id)

step = steps[state.current_step]

result = create_execution_result(
    state,
    step,
)

save_execution_result(
    record.id,
    result,
)

state = execute_current_step(
    state,
    steps,
)

state = update_agent_state(
    record.id,
    state,
)

print("STEP:", state.current_step)
print("STATUS:", state.status)


print("STEPS 3-5")

while state.status != "completed":

    state = get_agent_state(record.id)

    step = steps[state.current_step]

    result = create_execution_result(
        state,
        step,
    )

    save_execution_result(
        record.id,
        result,
    )

    state = execute_current_step(
        state,
        steps,
    )

    state = update_agent_state(
        record.id,
        state,
    )

    print(
        "STEP:",
        state.current_step,
        "STATUS:",
        state.status,
    )


print("FINAL RELOAD")

final_state = get_agent_state(
    record.id
)

print(
    "STEP:",
    final_state.current_step,
    "/",
    final_state.total_steps,
)

print(
    "STATUS:",
    final_state.status,
)

print(
    "PREVIOUS:",
    final_state.previous_action,
)

print(
    "NEXT:",
    final_state.next_action,
)

print(
    "RESULT:",
    final_state.step_result,
)


print("VERIFY FINAL RESULT")

final_result = get_execution_result(
    saved_result.id
)

print(
    "RESULT STEP:",
    final_result.step_number,
)

print(
    "RESULT STATUS:",
    final_result.status,
)


assert final_state.current_step == 5
assert final_state.total_steps == 5
assert final_state.status == "completed"
assert final_state.previous_action == "Review"
assert final_state.next_action is None

print("PASS: full execution-result E2E")