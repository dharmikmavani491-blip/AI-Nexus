from app.models.agent.agent_state import AgentState
from app.services.agent.agent_decision_service import execute_agent_loop

print("==============================================")
print("PHASE 16.3 MULTI-STEP LOOP VALIDATION")
print("==============================================")

# -------------------------------------------------
# Create a persisted-looking Agent state.
# -------------------------------------------------
state = AgentState(
    task="multi-step execution test",
    agent_state_id=1,
    status="running",
    current_step=0,
    total_steps=3,
)

execution_steps = [
    type(
        "Step",
        (),
        {
            "title": "Step 1",
            "description": "First step",
        },
    )(),
    type(
        "Step",
        (),
        {
            "title": "Step 2",
            "description": "Second step",
        },
    )(),
    type(
        "Step",
        (),
        {
            "title": "Step 3",
            "description": "Third step",
        },
    )(),
]

result = execute_agent_loop(
    state,
    execution_steps,
)

print("FINAL STEP:", result.current_step)
print("TOTAL STEPS:", result.total_steps)
print("STATUS:", result.status)

assert result.current_step == 3
assert result.total_steps == 3
assert result.status == "completed"

print("PASS: multi-step execution completed")
print("PASS: PHASE 16.3 MULTI-STEP LOOP")