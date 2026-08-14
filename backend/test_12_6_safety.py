from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_service import execute_current_step
from app.models.agent.agent_execution_step import AgentExecutionStep
from app.services.agent.agent_execution_service import execute_current_step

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


def test_completed_agent():
    state = AgentState(
        task="test",
        status="completed",
        current_step=5,
        total_steps=5,
    )

    try:
        execute_current_step(state, steps)
        print("FAIL: completed agent executed")
    except ValueError as e:
        print("PASS: completed agent blocked")
        print("      ", e)


def test_invalid_step():
    state = AgentState(
        task="test",
        status="running",
        current_step=5,
        total_steps=5,
    )

    try:
        execute_current_step(state, steps)
        print("FAIL: invalid step executed")
    except ValueError as e:
        print("PASS: invalid step blocked")
        print("      ", e)


def test_negative_step():
    state = AgentState(
        task="test",
        status="running",
        current_step=-1,
        total_steps=5,
    )

    try:
        execute_current_step(state, steps)
        print("FAIL: negative step executed")
    except ValueError as e:
        print("PASS: negative step blocked")
        print("      ", e)


test_completed_agent()
test_invalid_step()
test_negative_step()