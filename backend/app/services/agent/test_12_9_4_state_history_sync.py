from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import (
    save_agent_state,
    update_agent_state,
)

from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    validate_execution_history_against_state,
)


# ---------------------------------------------------------
# TEST 1 — Running Agent with matching history
# ---------------------------------------------------------

state = AgentState(
    task="12.9.4 running synchronization test",
    status="running",
    current_step=2,
    total_steps=5,
)

agent = save_agent_state(state)

steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze the task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Design",
        description="Plan the solution",
    ),
]

for step in steps:
    result = create_execution_result(state, step)
    save_execution_result(agent.id, result)

print("RUNNING AGENT ID:", agent.id)

assert validate_execution_history_against_state(agent.id) is True

print("PASS: running state/history synchronized")


# ---------------------------------------------------------
# TEST 2 — Empty history
# ---------------------------------------------------------

empty_state = AgentState(
    task="12.9.4 empty synchronization test",
    status="running",
    current_step=0,
    total_steps=5,
)

empty_agent = save_agent_state(empty_state)

assert (
    validate_execution_history_against_state(
        empty_agent.id
    )
    is True
)

print("PASS: empty state/history synchronized")


# ---------------------------------------------------------
# TEST 3 — Completed Agent
# ---------------------------------------------------------

completed_state = AgentState(
    task="12.9.4 completed synchronization test",
    status="completed",
    current_step=3,
    total_steps=3,
)

completed_agent = save_agent_state(completed_state)

completed_steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze the task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Design",
        description="Plan the solution",
    ),
    AgentExecutionStep(
        step_number=3,
        title="Review",
        description="Review the result",
    ),
]

for step in completed_steps:
    result = create_execution_result(
        completed_state,
        step,
    )
    save_execution_result(
        completed_agent.id,
        result,
    )

assert (
    validate_execution_history_against_state(
        completed_agent.id
    )
    is True
)

print("PASS: completed state/history synchronized")


print()
print("PASS: PHASE 12.9.4 STATE/HISTORY SYNCHRONIZATION")