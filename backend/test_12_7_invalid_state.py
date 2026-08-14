from app.services.agent.agent_state_service import (
    save_agent_state,
    get_agent_state,
)

from app.services.agent.agent_execution_service import (
    execute_current_step,
)

from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep


steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Design",
        description="Design",
    ),
    AgentExecutionStep(
        step_number=3,
        title="Implement",
        description="Implement",
    ),
    AgentExecutionStep(
        step_number=4,
        title="Test",
        description="Test",
    ),
    AgentExecutionStep(
        step_number=5,
        title="Review",
        description="Review",
    ),
]


def test_negative_persisted_step():
    state = AgentState(
        task="negative persisted state",
        status="running",
        current_step=-1,
        total_steps=5,
    )

    record = save_agent_state(state)
    restored = get_agent_state(record.id)

    try:
        execute_current_step(restored, steps)
        print("FAIL: negative persisted step executed")
    except ValueError as e:
        print("PASS: negative persisted step blocked")
        print("      ", e)


def test_persisted_step_beyond_total():
    state = AgentState(
        task="invalid persisted state",
        status="running",
        current_step=5,
        total_steps=5,
    )

    record = save_agent_state(state)
    restored = get_agent_state(record.id)

    try:
        execute_current_step(restored, steps)
        print("FAIL: persisted step beyond total executed")
    except ValueError as e:
        print("PASS: persisted step beyond total blocked")
        print("      ", e)


def test_completed_persisted_agent():
    state = AgentState(
        task="completed persisted state",
        status="completed",
        current_step=5,
        total_steps=5,
    )

    record = save_agent_state(state)
    restored = get_agent_state(record.id)

    try:
        execute_current_step(restored, steps)
        print("FAIL: completed persisted agent executed")
    except ValueError as e:
        print("PASS: completed persisted agent blocked")
        print("      ", e)


test_negative_persisted_step()
test_persisted_step_beyond_total()
test_completed_persisted_agent()