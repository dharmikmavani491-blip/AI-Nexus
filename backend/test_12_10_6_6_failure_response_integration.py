from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
    evaluate_failure_response,
    get_execution_results,
)


# ------------------------------------------------------------
# Create Agent
# ------------------------------------------------------------

state = AgentState(
    task="12.10.6.6 failure response integration",
    status="running",
    current_step=0,
    total_steps=3,
)

agent = save_agent_state(state)

# ------------------------------------------------------------
# Persist two consecutive failures
# ------------------------------------------------------------

save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=1,
        status="failed",
        result=None,
        error="Failure 1",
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
        error="Failure 2",
        execution_time_ms=11.0,
        completed_at="2026-08-12T11:00:01",
    ),
)

# ------------------------------------------------------------
# Evaluate failure response
# ------------------------------------------------------------

response = evaluate_failure_response(agent.id)

print("AGENT ID:", agent.id)
print("FAILURES:", response.failure_count)
print("CONSECUTIVE:", response.consecutive_failures)
print("RETRY:", response.should_retry)
print("ESCALATE:", response.should_escalate)
print("REASON:", response.reason)

assert response.failure_count == 2
assert response.consecutive_failures == 2
assert response.should_retry is False
assert response.should_escalate is True
assert response.reason is not None

print("PASS: failure response evaluated")

# ------------------------------------------------------------
# Verify execution history remains unchanged
# ------------------------------------------------------------

history = get_execution_results(agent.id)

assert len(history) == 2
assert [r.step_number for r in history] == [1, 2]
assert [r.status for r in history] == ["failed", "failed"]

print("PASS: execution history preserved")

# ------------------------------------------------------------
# Empty history
# ------------------------------------------------------------

empty_state = AgentState(
    task="12.10.6.6 empty failure response",
    status="running",
    current_step=0,
    total_steps=1,
)

empty_agent = save_agent_state(empty_state)

empty_response = evaluate_failure_response(empty_agent.id)

assert empty_response.failure_count == 0
assert empty_response.consecutive_failures == 0
assert empty_response.should_retry is False
assert empty_response.should_escalate is False

print("PASS: empty history handled")

print()
print("PASS: PHASE 12.10.6.6 FAILURE RESPONSE INTEGRATION")