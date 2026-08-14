from app.models.agent.agent_state import AgentState
from app.services.agent.agent_decision_service import execute_agent_loop

print("==============================================")
print("PHASE 16 FINAL VALIDATION")
print("==============================================")

state = AgentState(
    task="Phase 16 final validation",
    agent_state_id=10001,
    status="running",
    current_step=0,
    total_steps=3,
)

execution_steps = [
    type("Step", (), {
        "title": "Step 1",
        "description": "First step"
    })(),
    type("Step", (), {
        "title": "Step 2",
        "description": "Second step"
    })(),
    type("Step", (), {
        "title": "Step 3",
        "description": "Third step"
    })(),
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

print("PASS: multi-step execution")
print("PASS: all steps completed")
print("PASS: state synchronized")
print("PASS: final result preserved")
print("FINAL STEP:", result.current_step)
print("TOTAL STEPS:", result.total_steps)
print("STATUS:", result.status)

print()
print("==============================================")
print("PASS: PHASE 16 FINAL VALIDATION")
print("==============================================")
