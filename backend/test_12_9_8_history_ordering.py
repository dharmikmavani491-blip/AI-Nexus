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
# CREATE AGENT
# ---------------------------------------------------------

state = AgentState(
    task="12.9.8 history ordering test",
    status="running",
    current_step=0,
    total_steps=5,
)

agent = save_agent_state(state)

print("AGENT ID:", agent.id)


# ---------------------------------------------------------
# CREATE STEPS
# ---------------------------------------------------------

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


# ---------------------------------------------------------
# INSERT RESULTS IN NON-SEQUENTIAL ORDER
# ---------------------------------------------------------

insertion_order = [
    steps[4],
    steps[1],
    steps[3],
    steps[0],
    steps[2],
]

for step in insertion_order:
    result = create_execution_result(
        state,
        step,
    )

    save_execution_result(
        agent.id,
        result,
    )

print("PASS: results inserted in non-sequential order")


# ---------------------------------------------------------
# RETRIEVE HISTORY
# ---------------------------------------------------------

results = get_execution_results(
    agent.id
)

print("COUNT:", len(results))

assert len(results) == 5


# ---------------------------------------------------------
# VERIFY ORDER
# ---------------------------------------------------------

step_numbers = [
    result.step_number
    for result in results
]

print("STEP ORDER:", step_numbers)

assert step_numbers == [1, 2, 3, 4, 5]

print("PASS: execution history returned in step order")


# ---------------------------------------------------------
# VERIFY TITLES
# ---------------------------------------------------------

expected_titles = [
    "Understand",
    "Design",
    "Implement",
    "Test",
    "Review",
]

actual_titles = [
    result.result.split(": ")[1].split(" - ")[0]
    for result in results
]

assert actual_titles == expected_titles

print("PASS: execution result content order is stable")


# ---------------------------------------------------------
# VALIDATED HISTORY
# ---------------------------------------------------------

validated = get_validated_execution_history(
    agent.id
)

validated_steps = [
    result.step_number
    for result in validated
]

assert validated_steps == [1, 2, 3, 4, 5]

print("PASS: validated history ordering is stable")


print()
print("PASS: PHASE 12.9.8 HISTORY ORDERING")