from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
    get_execution_history_context,
    get_previous_execution_result,
    detect_failure_pattern,
    evaluate_failure_response,
)


print()
print("==============================================")
print("PHASE 12.10.6 FINAL VALIDATION")
print("==============================================")


# ------------------------------------------------------------
# Create Agent
# ------------------------------------------------------------

state = AgentState(
    task="12.10.6 final validation",
    status="running",
    current_step=0,
    total_steps=3,
)

agent = save_agent_state(state)

print("PASS: agent state created")
print("AGENT ID:", agent.id)


# ------------------------------------------------------------
# Persist mixed history
# ------------------------------------------------------------

save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=1,
        status="success",
        result="Step 1 completed",
        error=None,
        execution_time_ms=10.0,
        completed_at="2026-08-12T11:00:00",
    ),
)

save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=2,
        status="failed",
        result=None,
        error="Step 2 failed",
        execution_time_ms=12.0,
        completed_at="2026-08-12T11:00:01",
    ),
)

save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=3,
        status="failed",
        result=None,
        error="Step 3 failed",
        execution_time_ms=13.0,
        completed_at="2026-08-12T11:00:02",
    ),
)

print("PASS: execution history persisted")


# ------------------------------------------------------------
# History context
# ------------------------------------------------------------

context = get_execution_history_context(agent.id)

assert context.total_results == 3
assert context.completed_steps == 1
assert context.failed_steps == 2
assert context.last_step_number == 3
assert context.last_status == "failed"

print("PASS: history context")


# ------------------------------------------------------------
# Previous result
# ------------------------------------------------------------

previous = get_previous_execution_result(agent.id)

assert previous is not None
assert previous.step_number == 3
assert previous.status == "failed"
assert previous.error == "Step 3 failed"

print("PASS: previous failed result retrieved")


# ------------------------------------------------------------
# Failure pattern
# ------------------------------------------------------------

pattern = detect_failure_pattern(agent.id)

assert pattern.failure_count == 2
assert pattern.consecutive_failures == 2
assert pattern.has_failure_pattern is True

print("PASS: failure pattern detected")


# ------------------------------------------------------------
# Failure response
# ------------------------------------------------------------

response = evaluate_failure_response(agent.id)

assert response.failure_count == 2
assert response.consecutive_failures == 2
assert response.should_retry is False
assert response.should_escalate is True
assert response.reason is not None

print("PASS: failure response evaluated")


# ------------------------------------------------------------
# Consistency
# ------------------------------------------------------------

response_again = evaluate_failure_response(agent.id)

assert response_again.failure_count == response.failure_count
assert response_again.consecutive_failures == response.consecutive_failures
assert response_again.should_retry == response.should_retry
assert response_again.should_escalate == response.should_escalate
assert response_again.reason == response.reason

print("PASS: failure response consistency")


print()
print("==============================================")
print("PASS: PHASE 12.10.6 FINAL VALIDATION")
print("==============================================")