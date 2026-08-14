from app.models.agent.agent_state import AgentState
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    save_execution_result,
)
from app.models.agent.agent_execution_result import (
    AgentExecutionResult,
)
from app.services.agent.agent_decision_service import (
    decide_with_history,
    apply_history_decision_to_state,
)


print("=" * 46)
print("PHASE 14 FINAL VALIDATION")
print("=" * 46)


# -------------------------------------------------
# Create Agent
# -------------------------------------------------
state = AgentState(
    task="Phase 14 final decision test",
    status="running",
    current_step=0,
    total_steps=3,
)

saved = save_agent_state(state)
state.agent_state_id = saved.id

print("PASS: agent state created")
print("AGENT ID:", saved.id)


# -------------------------------------------------
# Normal decision
# -------------------------------------------------
decision = decide_with_history(state)

assert decision.next_action is not None

print("PASS: normal history-aware decision")


# -------------------------------------------------
# Apply decision
# -------------------------------------------------
updated = apply_history_decision_to_state(state)

assert updated.decision_confidence is not None
assert updated.decision_reason is not None

print("PASS: decision applied to state")


# -------------------------------------------------
# Create failed execution history
# -------------------------------------------------
failure_1 = AgentExecutionResult(
    step_number=1,
    status="failed",
    result=None,
    error="Test failure 1",
    execution_time_ms=10.0,
    completed_at="2026-08-12T15:00:00",
)

failure_2 = AgentExecutionResult(
    step_number=2,
    status="failed",
    result=None,
    error="Test failure 2",
    execution_time_ms=10.0,
    completed_at="2026-08-12T15:01:00",
)

save_execution_result(
    saved.id,
    failure_1,
)

save_execution_result(
    saved.id,
    failure_2,
)

print("PASS: failure history persisted")


# -------------------------------------------------
# Failure-aware decision
# -------------------------------------------------
failure_decision = decide_with_history(state)

assert failure_decision.should_escalate is True
assert failure_decision.should_retry is False

print("PASS: repeated failures trigger escalation")


# -------------------------------------------------
# Apply failure decision
# -------------------------------------------------
final_state = apply_history_decision_to_state(
    state
)

assert final_state.decision_reason is not None

print("PASS: failure decision applied to state")


print()
print("=" * 46)
print("PASS: PHASE 14 FINAL VALIDATION")
print("=" * 46)