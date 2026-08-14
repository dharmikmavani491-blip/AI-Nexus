from typing import Optional

from app.models.agent.agent_history_context import AgentHistoryContext


def evaluate_execution_outcome(
    history: AgentHistoryContext,
) -> Optional[str]:
    """
    Evaluate the overall outcome of an Agent execution
    from its persisted execution history.

    Returns:
        "success"  -> all recorded executions succeeded
        "partial"  -> both successful and failed executions exist
        "failed"   -> failures exist without successful executions
        None       -> no execution history exists
    """

    # -------------------------------------------------
    # No execution history
    # -------------------------------------------------
    if history.total_results == 0:
        return None

    # -------------------------------------------------
    # Complete success
    # -------------------------------------------------
    if (
        history.failed_steps == 0
        and history.completed_steps > 0
    ):
        return "success"

    # -------------------------------------------------
    # Mixed outcome
    # -------------------------------------------------
    if (
        history.completed_steps > 0
        and history.failed_steps > 0
    ):
        return "partial"

    # -------------------------------------------------
    # Failure
    # -------------------------------------------------
    if history.failed_steps > 0:
        return "failed"

    # -------------------------------------------------
    # Defensive fallback
    # -------------------------------------------------
    return None

def derive_learning_signal(
    history: AgentHistoryContext,
) -> Optional[str]:
    """
    Derive a simple learning signal from execution history.

    Returns:
        "positive" -> execution outcome is successful
        "mixed"    -> execution has both success and failure
        "negative" -> execution has failed
        None       -> no execution history
    """

    outcome = evaluate_execution_outcome(history)

    # -------------------------------------------------
    # No history
    # -------------------------------------------------
    if outcome is None:
        return None

    # -------------------------------------------------
    # Successful execution
    # -------------------------------------------------
    if outcome == "success":
        return "positive"

    # -------------------------------------------------
    # Mixed execution
    # -------------------------------------------------
    if outcome == "partial":
        return "mixed"

    # -------------------------------------------------
    # Failed execution
    # -------------------------------------------------
    if outcome == "failed":
        return "negative"

    return None