from app.models.prompt_lineage import (
    PromptNode,
    PromptLineage,
)


def create_prompt_lineage(prompt_versions):
    nodes = []

    previous = None

    for version in prompt_versions:
        nodes.append(
            PromptNode(
                version=version.version,
                parent_version=previous,
                quality_score=version.quality_score,
            )
        )

        previous = version.version

    return PromptLineage(nodes=nodes)