from typing import Optional

from app.models.agent.agent_history_context import AgentHistoryContext
from app.services.agent.agent_model_learning_service import (
    get_learning_signal,
)
from app.services.agent.agent_model_adjustment_service import (
    apply_learning_adjustment,
)
from app.utils.model_router import route_model


def select_adaptive_model(
    category: str,
    difficulty: str,
    history: Optional[AgentHistoryContext] = None,
) -> dict:
    """
    Select the best model using the existing base router
    plus historical execution learning.

    The existing route_model() remains the authoritative
    base routing mechanism.
    """

    routing = route_model(
        category,
        difficulty,
    )

    if not routing.get("ranking"):
        return routing

    ranking = routing["ranking"]

    # -------------------------------------------------
    # No history available.
    # -------------------------------------------------
    if history is None:
        selected = ranking[0]

        return {
            **routing,
            "best_model": selected,
            "ranking": ranking,
            "learning_signal": None,
            "adaptive": False,
        }

    # -------------------------------------------------
    # Convert execution history into learning signal.
    # -------------------------------------------------
    learning_signal = get_learning_signal(
        history
    )

    # -------------------------------------------------
    # Apply historical learning.
    # -------------------------------------------------
    adjusted_ranking = apply_learning_adjustment(
        ranking,
        learning_signal,
    )

    if not adjusted_ranking:
        adjusted_ranking = ranking

    selected = adjusted_ranking[0]

    return {
        **routing,
        "best_model": selected,
        "ranking": adjusted_ranking,
        "learning_signal": learning_signal,
        "adaptive": learning_signal is not None,
        "reason": (
            f"{selected['name']} selected using base model routing "
            f"and {learning_signal or 'no'} historical learning."
        ),
    }