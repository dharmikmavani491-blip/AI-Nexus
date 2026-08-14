from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_result import AgentExecutionResult
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
    detect_failure_pattern,
)


state = AgentState(
    task="12.10.6.4 failure pattern test",
    status="running",
    current_step=0,
    total_steps=3,
)

agent = save_agent_state(state)

# Step 1 - failed
save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=1,
        status="failed",
        result=None,
        error="Failure 1",
        execution_time_ms=10.0,
        completed_at="2026-08-12T10:54:00",
    ),
)

# Step 2 - failed
save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=2,
        status="failed",
        result=None,
        error="Failure 2",
        execution_time_ms=11.0,
        completed_at="2026-08-12T10:54:01",
    ),
)

# Step 3 - success
save_execution_result(
    agent.id,
    AgentExecutionResult(
        step_number=3,
        status="success",
        result="Recovered",
        error=None,
        execution_time_ms=12.0,
        completed_at="2026-08-12T10:54:02",
    ),
)

pattern = detect_failure_pattern(agent.id)

print("AGENT ID:", agent.id)
print("FAILURE COUNT:", pattern.failure_count)
print("CONSECUTIVE FAILURES:", pattern.consecutive_failures)
print("HAS FAILURE PATTERN:", pattern.has_failure_pattern)

assert pattern.failure_count == 2
assert pattern.consecutive_failures == 2
assert pattern.has_failure_pattern is True

print("PASS: failure pattern detected")
print("PASS: PHASE 12.10.6.4 FAILURE PATTERN")