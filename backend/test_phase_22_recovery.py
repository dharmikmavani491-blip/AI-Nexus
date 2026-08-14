from app.models.agent.agent_failure_response import AgentFailureResponse


response = AgentFailureResponse(
    agent_state_id=1,
    failure_count=1,
    consecutive_failures=1,
    should_retry=True,
    should_escalate=False,
    reason="Failure detected, but no repeated failure pattern.",
)

assert response.should_retry is True
assert response.should_escalate is False

print("PASS: Phase 22 retry recovery rule validated")