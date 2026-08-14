from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import save_agent_state

from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    get_execution_results,
    get_validated_execution_history,
)


# ---------------------------------------------------------
# Create Agent A
# ---------------------------------------------------------

state_a = AgentState(
    task="12.9.7 Agent A isolation test",
    status="running",
    current_step=0,
    total_steps=2,
)

agent_a = save_agent_state(state_a)


# ---------------------------------------------------------
# Create Agent B
# ---------------------------------------------------------

state_b = AgentState(
    task="12.9.7 Agent B isolation test",
    status="running",
    current_step=0,
    total_steps=2,
)

agent_b = save_agent_state(state_b)


# ---------------------------------------------------------
# Create Agent A history
# ---------------------------------------------------------

steps_a = [
    AgentExecutionStep(
        step_number=1,
        title="A-Understand",
        description="Analyze Agent A",
    ),
    AgentExecutionStep(
        step_number=2,
        title="A-Test",
        description="Test Agent A",
    ),
]

for step in steps_a:
    result = create_execution_result(
        state_a,
        step,
    )

    save_execution_result(
        agent_a.id,
        result,
    )


# ---------------------------------------------------------
# Create Agent B history
# ---------------------------------------------------------

steps_b = [
    AgentExecutionStep(
        step_number=1,
        title="B-Understand",
        description="Analyze Agent B",
    ),
]

for step in steps_b:
    result = create_execution_result(
        state_b,
        step,
    )

    save_execution_result(
        agent_b.id,
        result,
    )


# ---------------------------------------------------------
# Retrieve Agent A history
# ---------------------------------------------------------

history_a = get_execution_results(
    agent_a.id
)

print("AGENT A ID:", agent_a.id)
print("AGENT A COUNT:", len(history_a))

assert len(history_a) == 2

assert all(
    "Agent A" in result.result
    for result in history_a
)

print("PASS: Agent A history isolated")


# ---------------------------------------------------------
# Retrieve Agent B history
# ---------------------------------------------------------

history_b = get_execution_results(
    agent_b.id
)

print("AGENT B ID:", agent_b.id)
print("AGENT B COUNT:", len(history_b))

assert len(history_b) == 1

assert all(
    "Agent B" in result.result
    for result in history_b
)

print("PASS: Agent B history isolated")


# ---------------------------------------------------------
# Verify cross-contamination does not exist
# ---------------------------------------------------------

assert not any(
    "Agent B" in result.result
    for result in history_a
)

assert not any(
    "Agent A" in result.result
    for result in history_b
)

print("PASS: no cross-agent history contamination")


# ---------------------------------------------------------
# Validate both histories
# ---------------------------------------------------------

validated_a = get_validated_execution_history(
    agent_a.id
)

validated_b = get_validated_execution_history(
    agent_b.id
)

assert len(validated_a) == 2
assert len(validated_b) == 1

print("PASS: validated histories remain isolated")


print()
print("PASS: PHASE 12.9.7 HISTORY ISOLATION")