from app.models.prompt_history import PromptHistory
from app.models.prompt_version import PromptVersion


def create_prompt_history(
    versions: list[PromptVersion],
) -> PromptHistory:

    if not versions:
        return PromptHistory(
            total_versions=0,
            current_version=0,
            versions=[],
        )

    return PromptHistory(
        total_versions=len(versions),
        current_version=versions[-1].version,
        versions=versions,
    )