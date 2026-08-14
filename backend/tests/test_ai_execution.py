import pytest

from app.services.ai_execution_service import (
    classify_execution_error,
    execute_ai,
)


# ============================================================
# Phase 11.10.17
# AI Execution Error Regression Tests
# ============================================================


@pytest.mark.parametrize(
    "message, expected_category",
    [
        (
            "Error code: 429 insufficient_quota",
            "rate_limit",
        ),
        (
            "401 invalid api key",
            "authentication",
        ),
        (
            "403 permission denied",
            "permission",
        ),
        (
            "404 model not found",
            "not_found",
        ),
        (
            "request timeout",
            "timeout",
        ),
        (
            "connection error",
            "connection",
        ),
        (
            "unexpected provider failure",
            "provider_error",
        ),
    ],
)
def test_error_classification(message, expected_category):
    category, user_message = classify_execution_error(
        Exception(message)
    )

    assert category == expected_category
    assert user_message
    assert isinstance(user_message, str)


def test_unsupported_provider():
    result = execute_ai(
        provider="invalid_provider",
        model="test-model",
        prompt="Test prompt",
    )

    assert result.status == "failed"
    assert result.error_category == "provider_error"
    assert result.error_type == "ValueError"
    assert result.output_tokens == 0
    assert result.total_tokens == result.input_tokens
    assert result.estimated_cost == 0.0


def test_failed_execution_token_invariant(monkeypatch):
    from app.services.ai_execution_service import AnthropicAdapter

    def failing_execute(self, prompt, model):
        raise Exception(
            "Error code: 429 insufficient_quota "
            "credit_balance_exhausted"
        )

    monkeypatch.setattr(
        AnthropicAdapter,
        "execute",
        failing_execute,
    )

    result = execute_ai(
        provider="Anthropic",
        model="Claude",
        prompt="Test prompt",
    )

    assert result.status == "failed"
    assert result.error_category == "rate_limit"
    assert result.output_tokens == 0
    assert result.total_tokens == result.input_tokens
    assert result.estimated_cost == 0.0
    assert result.user_message == (
        "The AI provider has reached its rate limit "
        "or available quota."
    )