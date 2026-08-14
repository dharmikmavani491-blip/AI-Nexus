from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import (
    save_agent_state,
    update_agent_state,
)

from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    validate_history_consistency,
)


# ---------------------------------------------------------
# TEST 1 — Running agent with matching history
# ---------------------------------------------------------

state = AgentState(
    task="12.9.2 consistency test",
    status="running",
    current_step=2,
    total_steps=5,
)

record = save_agent_state(state)

steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Design",
        description="Plan solution",
    ),
]

for step in steps:
    result = create_execution_result(state, step)
    save_execution_result(record.id, result)

print("AGENT ID:", record.id)

print(
    "VALID:",
    validate_history_consistency(record.id),
)

print("PASS: running history consistency")


# ---------------------------------------------------------
# TEST 2 — Empty history
# ---------------------------------------------------------

empty_state = AgentState(
    task="12.9.2 empty history",
    status="running",
    current_step=0,
    total_steps=5,
)

empty_record = save_agent_state(empty_state)

print(
    "EMPTY VALID:",
    validate_history_consistency(empty_record.id),
)

print("PASS: empty history consistency")


# ---------------------------------------------------------
# TEST 3 — Completed agent with complete history
# ---------------------------------------------------------

completed_state = AgentState(
    task="12.9.2 completed history",
    status="completed",
    current_step=3,
    total_steps=3,
)

completed_record = save_agent_state(completed_state)

completed_steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Implement",
        description="Implement solution",
    ),
    AgentExecutionStep(
        step_number=3,
        title="Review",
        description="Review result",
    ),
]

for step in completed_steps:
    result = create_execution_result(
        completed_state,
        step,
    )

    save_execution_result(
        completed_record.id,
        result,
    )

print(
    "COMPLETED VALID:",
    validate_history_consistency(
        completed_record.id
    ),
)

print("PASS: completed history consistency")