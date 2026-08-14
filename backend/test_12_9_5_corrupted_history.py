from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import (
    save_agent_state,
)

from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    validate_execution_history_against_state,
)


def expect_failure(agent_id: int, label: str):
    try:
        validate_execution_history_against_state(agent_id)

    except ValueError as exc:
        print(f"PASS: {label}")
        print(f"       {exc}")
        return

    raise AssertionError(
        f"{label} was not rejected"
    )


# ---------------------------------------------------------
# TEST 1 — Missing execution step
# ---------------------------------------------------------

state = AgentState(
    task="12.9.5 missing step corruption",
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
        step_number=3,
        title="Implement",
        description="Write the code",
    ),
]

for step in steps:
    result = create_execution_result(state, step)
    save_execution_result(agent.id, result)

expect_failure(
    agent.id,
    "missing execution step blocked",
)


# ---------------------------------------------------------
# TEST 2 — Extra execution step
# ---------------------------------------------------------

state = AgentState(
    task="12.9.5 extra step corruption",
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
    AgentExecutionStep(
        step_number=3,
        title="Implement",
        description="Write the code",
    ),
]

for step in steps:
    result = create_execution_result(state, step)
    save_execution_result(agent.id, result)

expect_failure(
    agent.id,
    "extra execution step blocked",
)


# ---------------------------------------------------------
# TEST 3 — Completed Agent with incomplete history
# ---------------------------------------------------------

state = AgentState(
    task="12.9.5 incomplete completed-agent corruption",
    status="completed",
    current_step=5,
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
    AgentExecutionStep(
        step_number=3,
        title="Implement",
        description="Write the code",
    ),
]

for step in steps:
    result = create_execution_result(state, step)
    save_execution_result(agent.id, result)

expect_failure(
    agent.id,
    "completed Agent with incomplete history blocked",
)


# ---------------------------------------------------------
# TEST 4 — Running Agent with completed history
# ---------------------------------------------------------

state = AgentState(
    task="12.9.5 running-agent completed-history corruption",
    status="running",
    current_step=5,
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
    AgentExecutionStep(
        step_number=3,
        title="Implement",
        description="Write the code",
    ),
    AgentExecutionStep(
        step_number=4,
        title="Test",
        description="Test the solution",
    ),
    AgentExecutionStep(
        step_number=5,
        title="Review",
        description="Review the result",
    ),
]

for step in steps:
    result = create_execution_result(state, step)
    save_execution_result(agent.id, result)

expect_failure(
    agent.id,
    "running Agent with completed history blocked",
)


print()
print("PASS: PHASE 12.9.5 CORRUPTED HISTORY DETECTION")