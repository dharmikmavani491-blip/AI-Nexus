from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
)
from app.models.agent.agent_execution_result import AgentExecutionResult


# -------------------------------------------------
# Create Agent
# -------------------------------------------------

state = AgentState(
    task="12.10.6.1 failure persistence test",
    status="running",
    current_step=0,
    total_steps=1,
)

agent = save_agent_state(state)

print("AGENT ID:", agent.id)


# -------------------------------------------------
# Create failed execution result
# -------------------------------------------------

step = AgentExecutionStep(
    step_number=1,
    title="Test",
    description="Simulate failure",
)

failure = AgentExecutionResult(
    step_number=step.step_number,
    status="failed",
    result=None,
    error="Simulated execution failure",
    execution_time_ms=12.5,
    completed_at="2026-08-12T10:50:00",
)


# -------------------------------------------------
# Persist failed result
# -------------------------------------------------

saved = save_execution_result(
    agent.id,
    failure,
)

print("RESULT ID:", saved.id)
print("STEP:", saved.step_number)
print("STATUS:", saved.status)
print("RESULT:", saved.result)
print("ERROR:", saved.error)
print("TIME:", saved.execution_time_ms)
print("COMPLETED_AT:", saved.completed_at)


# -------------------------------------------------
# Assertions
# -------------------------------------------------

assert saved.agent_state_id == agent.id
assert saved.step_number == 1
assert saved.status == "failed"
assert saved.result is None
assert saved.error == "Simulated execution failure"
assert saved.execution_time_ms == 12.5
assert saved.completed_at == "2026-08-12T10:50:00"

print("PASS: failed execution result persisted")
print("PASS: PHASE 12.10.6.1 FAILURE PERSISTENCE")