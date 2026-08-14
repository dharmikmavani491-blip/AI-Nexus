import sqlite3

from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    get_execution_result,
)


state = AgentState(
    task="12.8.7 consistency test",
    status="running",
    current_step=0,
    total_steps=1,
)

state_record = save_agent_state(state)

step = AgentExecutionStep(
    step_number=1,
    title="Test",
    description="Verify consistency",
)

result = create_execution_result(state, step)

saved_result = save_execution_result(
    state_record.id,
    result,
)

loaded_result = get_execution_result(
    saved_result.id
)

print("AGENT STATE ID:", state_record.id)
print("RESULT ID:", saved_result.id)

print("STEP:", loaded_result.step_number)
print("STATUS:", loaded_result.status)
print("RESULT:", loaded_result.result)

assert loaded_result.step_number == step.step_number
assert loaded_result.status == "success"
assert loaded_result.result == result.result

print("PASS: execution result is consistent")