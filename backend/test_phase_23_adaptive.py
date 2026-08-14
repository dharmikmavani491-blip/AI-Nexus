from app.models.agent.agent_state import AgentState
from app.services.agent.agent_decision_service import decide_next_action


# -------------------------------------------------
# Phase 23 final adaptive decision validation
# -------------------------------------------------

state = AgentState(
    task="Test adaptive Agent execution",
    current_step=1,
    total_steps=2,
    status="running",
)

decision = decide_next_action(state)

assert decision.next_action == "Execute step 2"
assert decision.next_action is not None

print("PASS: Phase 23 adaptive execution decision validated")