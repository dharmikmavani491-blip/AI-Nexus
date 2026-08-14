from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import (
    save_agent_state,
    get_agent_state,
)

from app.services.agent.agent_execution_service import (
    get_current_execution_step,
    execute_current_step,
    create_execution_result,
    save_execution_result,
    get_execution_result,
)


print("========================================")
print("PHASE 12.8.9 FINAL VALIDATION")
print("========================================")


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


# -------------------------------------------------
# 1. Create initial state
# -------------------------------------------------

state = AgentState(
    task="12.8.9 final validation",
    status="running",
    current_step=0,
    total_steps=5,
)

record = save_agent_state(state)

print("PASS: agent state created")
print("AGENT ID:", record.id)


# -------------------------------------------------
# 2. Validate first step
# -------------------------------------------------

state = get_agent_state(record.id)

step = get_current_execution_step(
    state,
    steps,
)

assert step.step_number == 1
assert step.title == "Understand"

print("PASS: current execution step")


# -------------------------------------------------
# 3. Create and persist result
# -------------------------------------------------

result = create_execution_result(
    state,
    step,
)

assert result.step_number == 1
assert result.status == "success"
assert result.error is None

saved_result = save_execution_result(
    record.id,
    result,
)

print("PASS: execution result persisted")
print("RESULT ID:", saved_result.id)


# -------------------------------------------------
# 4. Retrieve result
# -------------------------------------------------

loaded_result = get_execution_result(
    saved_result.id
)

assert loaded_result.step_number == 1
assert loaded_result.status == "success"
assert loaded_result.result == result.result

print("PASS: execution result retrieved")


# -------------------------------------------------
# 5. Execute first step
# -------------------------------------------------

state = execute_current_step(
    state,
    steps,
)

assert state.current_step == 1
assert state.status == "running"
assert state.previous_action == "Understand"
assert state.next_action == "Design"

print("PASS: first step executed")


# -------------------------------------------------
# 6. Save updated state
# -------------------------------------------------

from app.services.agent.agent_state_service import update_agent_state

state = update_agent_state(
    record.id,
    state,
)

reloaded = get_agent_state(
    record.id
)

assert reloaded.current_step == 1
assert reloaded.previous_action == "Understand"
assert reloaded.next_action == "Design"

print("PASS: state persistence verified")


# -------------------------------------------------
# 7. Complete remaining execution
# -------------------------------------------------

while state.status != "completed":

    state = get_agent_state(
        record.id
    )

    step = get_current_execution_step(
        state,
        steps,
    )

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


# -------------------------------------------------
# 8. Final state validation
# -------------------------------------------------

final_state = get_agent_state(
    record.id
)

assert final_state.current_step == 5
assert final_state.total_steps == 5
assert final_state.status == "completed"
assert final_state.previous_action == "Review"
assert final_state.next_action is None

print("PASS: final agent state")


# -------------------------------------------------
# 9. Safety validation
# -------------------------------------------------

try:

    execute_current_step(
        final_state,
        steps,
    )

    print(
        "FAIL: completed agent was executable"
    )

except ValueError as e:

    assert (
        str(e)
        == "Cannot execute a step for a completed Agent."
    )

    print(
        "PASS: completed agent execution blocked"
    )


# -------------------------------------------------
# FINAL
# -------------------------------------------------

print()
print("========================================")
print("PHASE 12.8 FINAL RESULT")
print("========================================")
print("STATUS: COMPLETE")
print("AGENT ID:", record.id)
print("FINAL STEP:", final_state.current_step)
print("TOTAL STEPS:", final_state.total_steps)
print("FINAL STATUS:", final_state.status)
print("PREVIOUS:", final_state.previous_action)
print("NEXT:", final_state.next_action)
print("========================================")
print("PASS: PHASE 12.8")
print("========================================")