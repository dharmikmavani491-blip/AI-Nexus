from typing import Optional


def apply_learning_adjustment(
    ranking: list,
    learning_signal: Optional[str],
) -> list:
    """
    Adjust model ranking using the Agent's learned execution signal.

    The base model scores remain unchanged when there is
    insufficient history.

    Learning behavior:
        positive -> preserve the existing ranking
        mixed    -> preserve the existing ranking
        negative -> apply a small reliability-oriented adjustment
    """

    if not ranking:
        return []

    # -------------------------------------------------
    # No learning signal
    # -------------------------------------------------
    if learning_signal is None:
        return ranking

    # -------------------------------------------------
    # Positive / mixed history
    #
    # Do not disturb the established model router.
    # -------------------------------------------------
    if learning_signal in {"positive", "mixed"}:
        return ranking

    # -------------------------------------------------
    # Negative history
    #
    # Apply a small penalty to the currently selected
    # top model so repeated poor outcomes can influence
    # future selection without replacing the router.
    # -------------------------------------------------
    adjusted = []

    for index, model in enumerate(ranking):
        model_copy = dict(model)

        penalty = 2 if index == 0 else 0

        model_copy["learning_adjustment"] = -penalty
        model_copy["score"] = max(
            model_copy.get("score", 0) - penalty,
            0,
        )

        adjusted.append(model_copy)

    # -------------------------------------------------
    # Re-rank after learning adjustment.
    # -------------------------------------------------
    adjusted.sort(
        key=lambda model: model.get("score", 0),
        reverse=True,
    )

    return adjusted