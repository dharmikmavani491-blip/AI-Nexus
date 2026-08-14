from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import (
    save_agent_state,
    get_agent_state,
    update_agent_state,
)

from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    get_execution_results,
    get_validated_execution_history,
    validate_execution_history,
    validate_execution_history_against_state,
    execute_current_step,
)


print()
print("==============================================")
print("PHASE 12.9.9 FINAL VALIDATION")
print("==============================================")


# ---------------------------------------------------------
# EXECUTION PLAN
# ---------------------------------------------------------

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
# 1. CREATE AGENT
# ---------------------------------------------------------

state = AgentState(
    task="Phase 12.9 final validation",
    status="running",
    current_step=0,
    total_steps=5,
)

record = save_agent_state(state)

agent_id = record.id

print("PASS: agent state created")
print("AGENT ID:", agent_id)


# ---------------------------------------------------------
# 2. EXECUTE + PERSIST EVERY STEP
# ---------------------------------------------------------

for expected_step in range(1, 6):

    state = get_agent_state(agent_id)

    step = steps[state.current_step]

    execution_result = create_execution_result(
        state,
        step,
    )

    saved_result = save_execution_result(
        agent_id,
        execution_result,
    )

    state = execute_current_step(
        state,
        steps,
    )

    state = update_agent_state(
        agent_id,
        state,
    )

    assert saved_result.step_number == expected_step

    print(
        f"PASS: step {expected_step} "
        f"execution result persisted"
    )


# ---------------------------------------------------------
# 3. FINAL STATE
# ---------------------------------------------------------

final_state = get_agent_state(agent_id)

assert final_state.current_step == 5
assert final_state.total_steps == 5
assert final_state.status == "completed"
assert final_state.previous_action == "Review"
assert final_state.next_action is None

print("PASS: final agent state")


# ---------------------------------------------------------
# 4. RETRIEVE HISTORY
# ---------------------------------------------------------

history = get_execution_results(agent_id)

assert len(history) == 5

step_numbers = [
    result.step_number
    for result in history
]

assert step_numbers == [1, 2, 3, 4, 5]

print("PASS: complete execution history retrieved")
print("HISTORY STEPS:", step_numbers)


# ---------------------------------------------------------
# 5. VERIFY RESULT STATUS
# ---------------------------------------------------------

for result in history:

    assert result.status == "success"

print("PASS: all execution results successful")


# ---------------------------------------------------------
# 6. VALIDATE HISTORY
# ---------------------------------------------------------

assert validate_execution_history(
    agent_id
) is True

print("PASS: execution history validation")


# ---------------------------------------------------------
# 7. VALIDATED HISTORY
# ---------------------------------------------------------

validated_history = get_validated_execution_history(
    agent_id
)

assert len(validated_history) == 5

validated_steps = [
    result.step_number
    for result in validated_history
]

assert validated_steps == [1, 2, 3, 4, 5]

print("PASS: validated execution history")


# ---------------------------------------------------------
# 8. STATE/HISTORY SYNCHRONIZATION
# ---------------------------------------------------------

assert validate_execution_history_against_state(
    agent_id
) is True

print("PASS: state/history synchronization")


# ---------------------------------------------------------
# 9. VERIFY CONTENT
# ---------------------------------------------------------

expected_titles = [
    "Understand",
    "Design",
    "Implement",
    "Test",
    "Review",
]

for result, title in zip(
    history,
    expected_titles,
):

    assert title in result.result

print("PASS: execution result content verified")


# ---------------------------------------------------------
# 10. VERIFY PERSISTENCE AFTER RELOAD
# ---------------------------------------------------------

reloaded_state = get_agent_state(
    agent_id
)

reloaded_history = get_validated_execution_history(
    agent_id
)

assert reloaded_state.status == "completed"

assert reloaded_state.current_step == 5

assert len(reloaded_history) == 5

print("PASS: state/history persistence verified")


# ---------------------------------------------------------
# 11. COMPLETED AGENT SAFETY
# ---------------------------------------------------------

try:

    execute_current_step(
        reloaded_state,
        steps,
    )

    raise AssertionError(
        "Completed Agent execution was not blocked"
    )

except ValueError as exc:

    assert (
        str(exc)
        == "Cannot execute a step for a completed Agent."
    )

print("PASS: completed Agent execution blocked")


# ---------------------------------------------------------
# FINAL RESULT
# ---------------------------------------------------------

print()
print("==============================================")
print("PASS: PHASE 12.9.9 FINAL VALIDATION")
print("==============================================")