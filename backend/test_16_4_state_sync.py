from app.models.agent.agent_state import AgentState
from app.services.agent.agent_decision_service import execute_agent_loop

print("==============================================")
print("PHASE 16.4 STATE SYNCHRONIZATION")
print("==============================================")

state = AgentState(
    task="state synchronization test",
    agent_state_id=10000,
    status="running",
    current_step=0,
    total_steps=3,
)

execution_steps = [
    type("Step", (), {"title": "Step 1", "description": "First step"})(),
    type("Step", (), {"title": "Step 2", "description": "Second step"})(),
    type("Step", (), {"title": "Step 3", "description": "Third step"})(),
]

result = execute_agent_loop(
    state,
    execution_steps,
)

assert result.current_step == 3
assert result.total_steps == 3
assert result.status == "completed"
assert result.next_action is None
assert result.step_result is not None
assert result.previous_action is not None

print("CURRENT STEP:", result.current_step)
print("TOTAL STEPS:", result.total_steps)
print("STATUS:", result.status)
print("NEXT ACTION:", result.next_action)
print("STEP RESULT:", result.step_result)
print("PREVIOUS ACTION:", result.previous_action)

print("PASS: Agent state synchronized")
print("PASS: final completion state preserved")
print("PASS: PHASE 16.4 STATE SYNCHRONIZATION")
