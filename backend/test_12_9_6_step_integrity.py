from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import save_agent_state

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
# TEST 1 — Invalid zero step
# ---------------------------------------------------------

state = AgentState(
    task="12.9.6 zero step integrity test",
    status="running",
    current_step=1,
    total_steps=5,
)

agent = save_agent_state(state)

step = AgentExecutionStep(
    step_number=0,
    title="Invalid",
    description="Invalid step",
)

result = create_execution_result(state, step)
save_execution_result(agent.id, result)

expect_failure(
    agent.id,
    "zero step blocked",
)


# ---------------------------------------------------------
# TEST 2 — Negative step
# ---------------------------------------------------------

state = AgentState(
    task="12.9.6 negative step integrity test",
    status="running",
    current_step=1,
    total_steps=5,
)

agent = save_agent_state(state)

step = AgentExecutionStep(
    step_number=-1,
    title="Invalid",
    description="Invalid step",
)

result = create_execution_result(state, step)
save_execution_result(agent.id, result)

expect_failure(
    agent.id,
    "negative step blocked",
)


# ---------------------------------------------------------
# TEST 3 — Invalid execution status
# ---------------------------------------------------------

state = AgentState(
    task="12.9.6 invalid status integrity test",
    status="running",
    current_step=1,
    total_steps=5,
)

agent = save_agent_state(state)

step = AgentExecutionStep(
    step_number=1,
    title="Understand",
    description="Analyze the task",
)

result = create_execution_result(state, step)

result.status = "unknown"

save_execution_result(
    agent.id,
    result,
)

expect_failure(
    agent.id,
    "invalid execution status blocked",
)


# ---------------------------------------------------------
# TEST 4 — Valid history remains valid
# ---------------------------------------------------------

state = AgentState(
    task="12.9.6 valid integrity test",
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

assert (
    validate_execution_history_against_state(
        agent.id
    )
    is True
)

print("PASS: valid step integrity")


print()
print("PASS: PHASE 12.9.6 STEP INTEGRITY")