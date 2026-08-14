from app.models.agent.agent_state import AgentState
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    get_execution_history_context,
    get_previous_execution_result,
    validate_execution_history,
)
from app.models.agent.agent_execution_step import AgentExecutionStep


print("=" * 50)
print("PHASE 12.10.5 FINAL VALIDATION")
print("=" * 50)


# -------------------------------------------------
# Create Agent
# -------------------------------------------------

state = AgentState(
    task="12.10.5 final previous result test",
    status="running",
    current_step=0,
    total_steps=3,
)

agent = save_agent_state(state)

print("PASS: agent state created")
print("AGENT ID:", agent.id)


# -------------------------------------------------
# Create execution history
# -------------------------------------------------

steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Understand task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Implement",
        description="Implement solution",
    ),
    AgentExecutionStep(
        step_number=3,
        title="Review",
        description="Review solution",
    ),
]


for step in steps:
    result = create_execution_result(
        state,
        step,
    )

    saved = save_execution_result(
        agent.id,
        result,
    )

    print(
        f"PASS: step {saved.step_number} "
        "execution result persisted"
    )


# -------------------------------------------------
# Validate history
# -------------------------------------------------

assert validate_execution_history(
    agent.id
) is True

print("PASS: execution history validation")


# -------------------------------------------------
# Retrieve history context
# -------------------------------------------------

context = get_execution_history_context(
    agent.id
)

assert context.total_results == 3
assert context.completed_steps == 3
assert context.failed_steps == 0
assert context.last_step_number == 3
assert context.last_status == "success"

print("PASS: history context")


# -------------------------------------------------
# Validate previous result
# -------------------------------------------------

previous = get_previous_execution_result(
    agent.id
)

assert previous is not None
assert previous.step_number == 3
assert previous.status == "success"

print("PASS: previous result retrieved")


# -------------------------------------------------
# Validate previous result content
# -------------------------------------------------

assert previous.result == (
    "Executed step 3: Review - Review solution"
)

assert previous.error is None
assert previous.execution_time_ms == 0.0
assert previous.completed_at is not None

print("PASS: previous result content")


# -------------------------------------------------
# Validate context previous fields
# -------------------------------------------------

assert context.previous_step_number == 3
assert context.previous_status == "success"

assert context.previous_result == (
    "Executed step 3: Review - Review solution"
)

assert context.previous_error is None
assert context.previous_execution_time_ms == 0.0
assert context.previous_completed_at is not None

print("PASS: previous context fields")


# -------------------------------------------------
# Empty history validation
# -------------------------------------------------

empty_state = AgentState(
    task="12.10.5 empty history final test",
    status="running",
    current_step=0,
    total_steps=1,
)

empty_agent = save_agent_state(
    empty_state
)

empty_previous = get_previous_execution_result(
    empty_agent.id
)

assert empty_previous is None

print("PASS: empty history previous result")


# -------------------------------------------------
# Final
# -------------------------------------------------

print()
print("=" * 50)
print("PASS: PHASE 12.10.5 FINAL VALIDATION")
print("=" * 50)