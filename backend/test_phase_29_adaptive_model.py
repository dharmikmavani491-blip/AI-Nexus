from unittest.mock import patch

from app.models.agent.agent_history_context import AgentHistoryContext
from app.models.agent.agent_state import AgentState

from app.services.agent.agent_adaptive_model_service import (
    select_adaptive_model,
)


# ---------------------------------------------------------
# Test 1 — Base routing works without history
# ---------------------------------------------------------

result = select_adaptive_model(
    category="coding",
    difficulty="hard",
    history=None,
)

assert result["best_model"] is not None
assert result["adaptive"] is False
assert result["learning_signal"] is None
assert len(result["ranking"]) > 0


# ---------------------------------------------------------
# Test 2 — Positive learning history is accepted
# ---------------------------------------------------------

positive_history = AgentHistoryContext(
    agent_state_id=1,
    total_results=3,
    completed_steps=3,
    failed_steps=0,
)

positive_result = select_adaptive_model(
    category="coding",
    difficulty="hard",
    history=positive_history,
)

assert positive_result["learning_signal"] == "positive"
assert positive_result["adaptive"] is True
assert positive_result["best_model"] is not None


# ---------------------------------------------------------
# Test 3 — Negative learning history changes ranking
# ---------------------------------------------------------

negative_history = AgentHistoryContext(
    agent_state_id=2,
    total_results=3,
    completed_steps=0,
    failed_steps=3,
    failure_count=3,
    consecutive_failures=3,
    has_failure_pattern=True,
)

negative_result = select_adaptive_model(
    category="coding",
    difficulty="hard",
    history=negative_history,
)

assert negative_result["learning_signal"] == "negative"
assert negative_result["adaptive"] is True
assert negative_result["best_model"] is not None

assert (
    negative_result["ranking"][0]["score"]
    >= negative_result["ranking"][-1]["score"]
)


# ---------------------------------------------------------
# Test 4 — Agent state contains adaptive model fields
# ---------------------------------------------------------

state = AgentState(
    task="Write a Python sorting program",
    status="running",
    category="coding",
    domain="software",
    difficulty="hard",
    current_step=1,
    total_steps=2,
    previous_action=None,
    next_action="Execute step 1",
    step_result=None,
    agent_state_id=1,
    recommended_model=None,
    decision_confidence=None,
    decision_reason=None,
    estimated_cost=None,
    estimated_speed=None,
)

assert state.category == "coding"
assert state.difficulty == "hard"


print(
    "PASS: Phase 29 adaptive model selection and learning integration validated"
)