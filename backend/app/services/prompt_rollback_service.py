from app.models.prompt_rollback import PromptRollback


def rollback_prompt(prompt_history, version: int):

    for prompt_version in prompt_history.versions:

        if prompt_version.version == version:
            return PromptRollback(
                rollback_to_version=version,
                restored_prompt=prompt_version.optimized_prompt,
                quality_score=prompt_version.quality_score,
                success=True,
            )

    return PromptRollback(
        rollback_to_version=version,
        restored_prompt="",
        quality_score=0.0,
        success=False,
    )