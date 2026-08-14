from app.models.agent.agent_state import AgentState
from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_state_resume import resume_agent
from app.services.agent.agent_decision_service import execute_agent_loop
from app.models.agent.agent_execution_step import AgentExecutionStep


# ---------------------------------------------------------
# Create persisted Agent with one completed step remaining
# ---------------------------------------------------------
state = AgentState(
    task="Test resume execution",
    status="running",
    current_step=1,
    total_steps=2,
)

save_agent_state(state)

record_id = state.agent_state_id

assert record_id is not None


# ---------------------------------------------------------
# Resume persisted Agent
# ---------------------------------------------------------
resumed_state = resume_agent(record_id)

assert resumed_state.agent_state_id == record_id
assert resumed_state.current_step == 1
assert resumed_state.status == "running"


# ---------------------------------------------------------
# Existing execution plan
# ---------------------------------------------------------
execution_steps = [
    AgentExecutionStep(
        step_number=1,
        title="Step 1",
        description="Already completed",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Step 2",
        description="Resume execution",
    ),
]


# ---------------------------------------------------------
# Continue execution from persisted step
# ---------------------------------------------------------
final_state = execute_agent_loop(
    resumed_state,
    execution_steps,
)


# ---------------------------------------------------------
# Final validation
# ---------------------------------------------------------
assert final_state.agent_state_id == record_id
assert final_state.current_step == 2
assert final_state.total_steps == 2
assert final_state.status == "completed"
assert final_state.next_action is None

print("PASS: Phase 24 resume execution and state synchronization validated")