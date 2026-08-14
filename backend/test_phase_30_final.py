from app.models.agent.agent_history_context import AgentHistoryContext
from app.services.agent.agent_outcome_service import (
    evaluate_execution_outcome,
)
from app.services.agent.agent_model_learning_service import (
    get_learning_signal,
)
from app.services.agent.agent_model_adjustment_service import (
    apply_learning_adjustment,
)


# -------------------------------------------------
# Phase 30 Final Validation
# -------------------------------------------------

# 1. Complete success
success_history = AgentHistoryContext(
    agent_state_id=1,
    total_results=3,
    completed_steps=3,
    failed_steps=0,
)

assert evaluate_execution_outcome(success_history) == "success"
assert get_learning_signal(success_history) == "positive"


# 2. Complete failure
failed_history = AgentHistoryContext(
    agent_state_id=2,
    total_results=3,
    completed_steps=0,
    failed_steps=3,
)

assert evaluate_execution_outcome(failed_history) == "failed"
assert get_learning_signal(failed_history) == "negative"


# 3. Partial execution
partial_history = AgentHistoryContext(
    agent_state_id=3,
    total_results=3,
    completed_steps=2,
    failed_steps=1,
)

assert evaluate_execution_outcome(partial_history) == "partial"


# 4. Model adjustment
ranking = [
    {
        "name": "GPT-5.5",
        "score": 92,
    },
    {
        "name": "Claude",
        "score": 90,
    },
]

adjusted = apply_learning_adjustment(
    ranking,
    "positive",
)

assert len(adjusted) == 2
assert all(
    "name" in model and "score" in model
    for model in adjusted
)


# 5. Core imports
from app.services.agent.agent_decision_service import (
    decide_with_history,
    execute_decision,
    execute_agent_loop,
)

# 5. Core imports
from app.services.agent.agent_decision_service import (
    decide_with_history,
    execute_decision,
    execute_agent_loop,
)

print(
    "PASS: Phase 30 final AI Nexus integration validated"
)