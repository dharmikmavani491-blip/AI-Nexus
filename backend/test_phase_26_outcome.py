from app.models.agent.agent_history_context import AgentHistoryContext
from app.services.agent.agent_outcome_service import (
    evaluate_execution_outcome,
    derive_learning_signal,
)


# -------------------------------------------------
# Successful execution
# -------------------------------------------------
success_history = AgentHistoryContext(
    agent_state_id=1,
    total_results=2,
    completed_steps=2,
    failed_steps=0,
)

assert evaluate_execution_outcome(success_history) == "success"
assert derive_learning_signal(success_history) == "positive"


# -------------------------------------------------
# Partial execution
# -------------------------------------------------
partial_history = AgentHistoryContext(
    agent_state_id=2,
    total_results=2,
    completed_steps=1,
    failed_steps=1,
)

assert evaluate_execution_outcome(partial_history) == "partial"
assert derive_learning_signal(partial_history) == "mixed"


# -------------------------------------------------
# Failed execution
# -------------------------------------------------
failed_history = AgentHistoryContext(
    agent_state_id=3,
    total_results=1,
    completed_steps=0,
    failed_steps=1,
)

assert evaluate_execution_outcome(failed_history) == "failed"
assert derive_learning_signal(failed_history) == "negative"


# -------------------------------------------------
# No execution history
# -------------------------------------------------
empty_history = AgentHistoryContext(
    agent_state_id=4,
)

assert evaluate_execution_outcome(empty_history) is None
assert derive_learning_signal(empty_history) is None


print("PASS: Phase 26 outcome intelligence and learning signal validated")