from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep

from app.services.agent.agent_state_service import save_agent_state
from app.services.agent.agent_execution_service import (
    create_execution_result,
    save_execution_result,
    validate_execution_history,
)


def create_result(agent_id, state, step_number, title):
    step = AgentExecutionStep(
        step_number=step_number,
        title=title,
        description=f"Step {step_number}",
    )

    result = create_execution_result(
        state,
        step,
    )

    save_execution_result(
        agent_id,
        result,
    )


# ---------------------------------------------------------
# TEST 1 — Normal contiguous history
# ---------------------------------------------------------

state = AgentState(
    task="12.9.3 normal history",
    status="running",
    current_step=3,
    total_steps=5,
)

record = save_agent_state(state)

create_result(record.id, state, 1, "Understand")
create_result(record.id, state, 2, "Design")
create_result(record.id, state, 3, "Implement")

assert validate_execution_history(record.id) is True

print("PASS: contiguous history")


# ---------------------------------------------------------
# TEST 2 — Empty history
# ---------------------------------------------------------

empty_state = AgentState(
    task="12.9.3 empty history",
    status="running",
    current_step=0,
    total_steps=5,
)

empty_record = save_agent_state(empty_state)

assert validate_execution_history(empty_record.id) is True

print("PASS: empty history")


# ---------------------------------------------------------
# TEST 3 — Duplicate step detection
# ---------------------------------------------------------

duplicate_state = AgentState(
    task="12.9.3 duplicate history",
    status="running",
    current_step=2,
    total_steps=5,
)

duplicate_record = save_agent_state(
    duplicate_state
)

create_result(
    duplicate_record.id,
    duplicate_state,
    1,
    "Understand",
)

create_result(
    duplicate_record.id,
    duplicate_state,
    1,
    "Duplicate",
)

try:
    validate_execution_history(
        duplicate_record.id
    )

    raise AssertionError(
        "Duplicate step was not rejected"
    )

except ValueError as exc:
    assert (
        "duplicate" in str(exc).lower()
    )

    print(
        "PASS: duplicate step blocked"
    )


# ---------------------------------------------------------
# TEST 4 — Missing step detection
# ---------------------------------------------------------

missing_state = AgentState(
    task="12.9.3 missing history",
    status="running",
    current_step=3,
    total_steps=5,
)

missing_record = save_agent_state(
    missing_state
)

create_result(
    missing_record.id,
    missing_state,
    1,
    "Understand",
)

create_result(
    missing_record.id,
    missing_state,
    3,
    "Implement",
)

try:
    validate_execution_history(
        missing_record.id
    )

    raise AssertionError(
        "Missing step was not rejected"
    )

except ValueError as exc:
    assert (
        "non-contiguous" in str(exc).lower()
        or "missing" in str(exc).lower()
    )

    print(
        "PASS: missing step blocked"
    )


print()
print("PASS: PHASE 12.9.3 HISTORY VALIDATION")