from app.models.agent.agent_state import AgentState
from app.services.agent.agent_state_service import save_agent_state
from app.models.execution_plan import ExecutionPlan
from app.services.agent.agent_decision_service import execute_decision
from app.services.agent.agent_execution_service import (
    get_execution_results,
)


print("=" * 46)
print("PHASE 15 FINAL VALIDATION")
print("=" * 46)


# -------------------------------------------------
# Create Agent
# -------------------------------------------------
state = AgentState(
    task="Phase 15 execution bridge test",
    status="running",
    current_step=0,
    total_steps=1,
)

saved = save_agent_state(state)

state.agent_state_id = saved.id

print("PASS: agent state created")
print("AGENT ID:", saved.id)


# -------------------------------------------------
# Execution plan
# -------------------------------------------------
plan = ExecutionPlan(
    steps=[
        {
            "step": 1,
            "title": "Execute task",
            "description": "Execute the requested task",
        }
    ]
)


# -------------------------------------------------
# Execute decision
# -------------------------------------------------
result_state = execute_decision(
    state,
    plan.steps,
)

print("PASS: decision executed")


# -------------------------------------------------
# Verify state
# -------------------------------------------------
assert result_state.current_step == 1
assert result_state.status == "completed"

print("PASS: Agent state synchronized")


# -------------------------------------------------
# Verify persisted history
# -------------------------------------------------
history = get_execution_results(
    state.agent_state_id
)

assert len(history) == 1
assert history[0].step_number == 1
assert history[0].status == "success"

print("PASS: execution result persisted")
print("HISTORY COUNT:", len(history))
print("STEP:", history[0].step_number)
print("STATUS:", history[0].status)


# -------------------------------------------------
# Verify result content
# -------------------------------------------------
assert history[0].result is not None

print("PASS: execution result content preserved")


print()
print("=" * 46)
print("PASS: PHASE 15 FINAL VALIDATION")
print("=" * 46)