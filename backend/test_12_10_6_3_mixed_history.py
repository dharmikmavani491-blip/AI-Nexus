from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
    get_execution_results,
    get_execution_history_context,
)


# -------------------------------------------------
# Create Agent
# -------------------------------------------------

state = AgentState(
    task="12.10.6.3 mixed success failure test",
    status="running",
    current_step=0,
    total_steps=3,
)

agent = save_agent_state(state)

print("AGENT ID:", agent.id)


# -------------------------------------------------
# Step 1 - SUCCESS
# -------------------------------------------------

step1 = AgentExecutionResult(
    step_number=1,
    status="success",
    result="Step 1 completed successfully",
    error=None,
    execution_time_ms=10.0,
    completed_at="2026-08-12T10:53:00",
)

save_execution_result(agent.id, step1)

print("PASS: step 1 success persisted")


# -------------------------------------------------
# Step 2 - FAILED
# -------------------------------------------------

step2 = AgentExecutionResult(
    step_number=2,
    status="failed",
    result=None,
    error="Step 2 intentionally failed",
    execution_time_ms=20.0,
    completed_at="2026-08-12T10:53:01",
)

save_execution_result(agent.id, step2)

print("PASS: step 2 failure persisted")


# -------------------------------------------------
# Step 3 - SUCCESS
# -------------------------------------------------

step3 = AgentExecutionResult(
    step_number=3,
    status="success",
    result="Step 3 completed successfully",
    error=None,
    execution_time_ms=15.0,
    completed_at="2026-08-12T10:53:02",
)

save_execution_result(agent.id, step3)

print("PASS: step 3 success persisted")


# -------------------------------------------------
# Retrieve complete history
# -------------------------------------------------

history = get_execution_results(agent.id)

assert len(history) == 3

print("HISTORY COUNT:", len(history))
print(
    "HISTORY STATUSES:",
    [result.status for result in history],
)

assert [result.step_number for result in history] == [1, 2, 3]

assert history[0].status == "success"
assert history[1].status == "failed"
assert history[2].status == "success"

assert history[1].error == "Step 2 intentionally failed"

print("PASS: mixed execution history preserved")


# -------------------------------------------------
# Retrieve context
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
# Validate aggregate counts
# -------------------------------------------------

assert context.total_results == 3
assert context.completed_steps == 2
assert context.failed_steps == 1

print("PASS: mixed success/failure counts")


# -------------------------------------------------
# Validate latest result
# -------------------------------------------------

assert context.last_step_number == 3
assert context.last_status == "success"
assert context.last_result == (
    "Step 3 completed successfully"
)

print("PASS: latest successful result identified")


# -------------------------------------------------
# Validate previous-result context
# -------------------------------------------------

assert context.previous_step_number == 3
assert context.previous_status == "success"
assert context.previous_result == (
    "Step 3 completed successfully"
)

assert context.previous_error is None
assert context.previous_execution_time_ms == 15.0

print("PASS: previous result context")


# -------------------------------------------------
# Verify failed step remains in history
# -------------------------------------------------

failed_results = [
    result
    for result in history
    if result.status == "failed"
]

assert len(failed_results) == 1
assert failed_results[0].step_number == 2
assert failed_results[0].error == (
    "Step 2 intentionally failed"
)

print("PASS: failed step remains preserved")


# -------------------------------------------------
# Final
# -------------------------------------------------

print()
print("PASS: PHASE 12.10.6.3 MIXED HISTORY")