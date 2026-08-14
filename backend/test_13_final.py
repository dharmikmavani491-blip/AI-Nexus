from app.models.agent.agent_state import AgentState
from app.services.agent.agent_decision_service import (
    decide_next_action,
    apply_decision_to_state,
)


print("==============================================")
print("PHASE 13 FINAL VALIDATION")
print("==============================================")


# -------------------------------------------------
# Running Agent
# -------------------------------------------------

state = AgentState(
    task="Phase 13 final test",
    status="running",
    current_step=0,
    total_steps=3,
)

decision = decide_next_action(state)
state = apply_decision_to_state(state, decision)

assert state.next_action == "Execute step 1"
assert state.decision_confidence == 80

print("PASS: running Agent decision")


# -------------------------------------------------
# Existing next action
# -------------------------------------------------

state.next_action = "Test solution"

decision = decide_next_action(state)

assert decision.next_action == "Test solution"

print("PASS: existing next action preserved")


# -------------------------------------------------
# Completed Agent
# -------------------------------------------------

completed = AgentState(
    task="completed test",
    status="completed",
    current_step=3,
    total_steps=3,
)

decision = decide_next_action(completed)

assert decision.next_action is None
assert decision.confidence == 100

print("PASS: completed Agent decision")


# -------------------------------------------------
# Failed Agent
# -------------------------------------------------

failed = AgentState(
    task="failed test",
    status="failed",
    current_step=1,
    total_steps=3,
)

decision = decide_next_action(failed)

assert decision.should_escalate is True
assert decision.should_retry is False

print("PASS: failed Agent escalation")


print()
print("==============================================")
print("PASS: PHASE 13 FINAL VALIDATION")
print("==============================================")