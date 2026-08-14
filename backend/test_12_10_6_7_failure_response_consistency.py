from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
    evaluate_failure_response,
)


state = AgentState(
    task="12.10.6.7 failure response consistency",
    status="running",
    current_step=0,
    total_steps=3,
)

agent = save_agent_state(state)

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

first = evaluate_failure_response(agent.id)
second = evaluate_failure_response(agent.id)

assert first.failure_count == second.failure_count
assert first.consecutive_failures == second.consecutive_failures
assert first.should_retry == second.should_retry
assert first.should_escalate == second.should_escalate
assert first.reason == second.reason

print("AGENT ID:", agent.id)
print("FAILURES:", first.failure_count)
print("CONSECUTIVE:", first.consecutive_failures)
print("RETRY:", first.should_retry)
print("ESCALATE:", first.should_escalate)

print("PASS: failure response is deterministic")
print("PASS: repeated evaluation is consistent")

print()
print("PASS: PHASE 12.10.6.7 FAILURE RESPONSE CONSISTENCY")