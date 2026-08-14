from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
    get_execution_history_context,
    get_previous_execution_result,
)


# -------------------------------------------------
# Create Agent
# -------------------------------------------------

state = AgentState(
    task="12.10.6.2 failure context test",
    status="running",
    current_step=0,
    total_steps=1,
)

agent = save_agent_state(state)

print("AGENT ID:", agent.id)


# -------------------------------------------------
# Persist failed result
# -------------------------------------------------

failure = AgentExecutionResult(
    step_number=1,
    status="failed",
    result=None,
    error="Test failure for history context",
    execution_time_ms=25.5,
    completed_at="2026-08-12T10:52:00",
)

saved = save_execution_result(
    agent.id,
    failure,
)

print("RESULT ID:", saved.id)
print("PASS: failed result persisted")


# -------------------------------------------------
# Retrieve previous result
# -------------------------------------------------

previous = get_previous_execution_result(
    agent.id
)

assert previous is not None
assert previous.step_number == 1
assert previous.status == "failed"
assert previous.result is None
assert previous.error == "Test failure for history context"
assert previous.execution_time_ms == 25.5
assert previous.completed_at == "2026-08-12T10:52:00"

print("PASS: failed previous result retrieved")


# -------------------------------------------------
# Retrieve history context
# -------------------------------------------------

context = get_execution_history_context(
    agent.id
)

print("TOTAL:", context.total_results)
print("COMPLETED:", context.completed_steps)
print("FAILED:", context.failed_steps)
print("LAST STEP:", context.last_step_number)
print("LAST STATUS:", context.last_status)
print("PREVIOUS STEP:", context.previous_step_number)
print("PREVIOUS STATUS:", context.previous_status)
print("PREVIOUS RESULT:", context.previous_result)
print("PREVIOUS ERROR:", context.previous_error)


# -------------------------------------------------
# Validate failure-aware context
# -------------------------------------------------

assert context.total_results == 1
assert context.completed_steps == 0
assert context.failed_steps == 1

assert context.last_step_number == 1
assert context.last_status == "failed"

assert context.previous_step_number == 1
assert context.previous_status == "failed"
assert context.previous_result is None
assert context.previous_error == (
    "Test failure for history context"
)

assert context.previous_execution_time_ms == 25.5
assert context.previous_completed_at == (
    "2026-08-12T10:52:00"
)

print("PASS: failure-aware history context")


# -------------------------------------------------
# Final
# -------------------------------------------------

print()
print("PASS: PHASE 12.10.6.2 FAILURE CONTEXT")