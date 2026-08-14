from typing import Optional

from app.models.agent.agent_history_context import AgentHistoryContext


def get_learning_signal(
    history: AgentHistoryContext,
) -> Optional[str]:
    """
    Convert persisted execution history into a simple
    model-selection learning signal.

    Returns:
        "positive" -> execution history is predominantly successful
        "negative" -> repeated failure pattern exists
        "mixed"    -> both success and failure are present
        None       -> insufficient history
    """

    if history.total_results == 0:
        return None

    if history.has_failure_pattern:
        return "negative"

    if (
        history.completed_steps > 0
        and history.failed_steps == 0
    ):
        return "positive"

    if (
        history.completed_steps > 0
        and history.failed_steps > 0
    ):
        return "mixed"

    if history.failed_steps > 0:
        return "negative"

    return None