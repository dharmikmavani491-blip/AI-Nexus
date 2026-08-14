import time

from app.utils.token_counter import count_tokens
from app.utils.cost_estimator import estimate_cost
from app.models.ai_execution import AIExecutionResult

from app.services.providers.openai import OpenAIAdapter
from app.services.providers.anthropic import AnthropicAdapter
from app.services.providers.google_ai import GoogleAIAdapter


def classify_execution_error(error: Exception):
    """
    Convert provider/API exceptions into a standardized
    AI Nexus error category and user-friendly message.
    """

    error_text = str(error).lower()
    error_type = type(error).__name__.lower()

    # --------------------------------------------------------
    # 429 / Rate Limit / Quota
    # --------------------------------------------------------

    if (
        "429" in error_text
        or "rate limit" in error_text
        or "ratelimit" in error_type
        or "quota" in error_text
        or "insufficient_quota" in error_text
        or "credit_balance_exhausted" in error_text
    ):
        return (
            "rate_limit",
            "The AI provider has reached its rate limit or available quota.",
        )

    # --------------------------------------------------------
    # 401 / Authentication
    # --------------------------------------------------------

    if (
        "401" in error_text
        or "authentication" in error_text
        or "unauthorized" in error_text
        or "invalid api key" in error_text
        or "invalid_api_key" in error_text
    ):
        return (
            "authentication",
            "The AI provider API key is missing, invalid, or unauthorized.",
        )

    # --------------------------------------------------------
    # 403 / Permission
    # --------------------------------------------------------

    if (
        "403" in error_text
        or "permission" in error_text
        or "forbidden" in error_text
        or "access denied" in error_text
    ):
        return (
            "permission",
            "The AI provider denied permission to use this resource.",
        )

    # --------------------------------------------------------
    # 404 / Resource or Model
    # --------------------------------------------------------

    if (
        "404" in error_text
        or "not found" in error_text
        or "model_not_found" in error_text
        or "model not found" in error_text
    ):
        return (
            "not_found",
            "The requested AI model or provider resource was not found.",
        )

    # --------------------------------------------------------
    # Timeout
    # --------------------------------------------------------

    if (
        "timeout" in error_text
        or "timed out" in error_text
        or "timeoutexception" in error_type
    ):
        return (
            "timeout",
            "The AI provider took too long to respond.",
        )

    # --------------------------------------------------------
    # Connection
    # --------------------------------------------------------

    if (
        "connection" in error_text
        or "connectionerror" in error_type
        or "connecterror" in error_type
        or "network" in error_text
    ):
        return (
            "connection",
            "The AI provider could not be reached.",
        )

    # --------------------------------------------------------
    # Unknown Provider Error
    # --------------------------------------------------------

    return (
        "provider_error",
        "The AI provider failed to process the request.",
    )


def execute_ai(
    provider: str,
    model: str,
    prompt: str,
) -> AIExecutionResult:
    """
    Execute an AI request through the appropriate provider adapter.

    Provider/API errors are handled gracefully so that AI Nexus
    does not crash when an API is unavailable.
    """

    start_time = time.perf_counter()

    # ------------------------------------------------------------
    # Normalize Provider
    # ------------------------------------------------------------

    provider_key = provider.strip().lower()

    # ------------------------------------------------------------
    # Provider Adapter Selection
    # ------------------------------------------------------------

    adapters = {
        "openai": OpenAIAdapter(),
        "anthropic": AnthropicAdapter(),
        "google ai": GoogleAIAdapter(),
        "google": GoogleAIAdapter(),
    }

    adapter = adapters.get(provider_key)

    adapter = adapters.get(provider_key)

    if adapter is None:
        execution_time_ms = (
        time.perf_counter() - start_time
        ) * 1000

        input_tokens = count_tokens(prompt)

        error = ValueError(
            f"Unsupported AI provider: {provider}"
        )

        error_category, user_message = (
            classify_execution_error(error)
        )

        return AIExecutionResult(
            provider=provider,
            model=model,
            status="failed",
            response="",

            error_type=type(error).__name__,
            error_category=error_category,
            error_message=str(error),
            user_message="The selected AI provider is not supported.",

            input_tokens=input_tokens,
            output_tokens=0,
            total_tokens=input_tokens,

            estimated_cost=0.0,

            execution_time_ms=round(
                execution_time_ms,
                2,
            ),
        )
    # ------------------------------------------------------------
    # Execute
    # ------------------------------------------------------------

    try:
        response = adapter.execute(
            prompt=prompt,
            model=model,
        )

    except Exception as e:

        execution_time_ms = (
            time.perf_counter() - start_time
        ) * 1000

        input_tokens = count_tokens(prompt)

        error_category, user_message = (
            classify_execution_error(e)
        )

        return AIExecutionResult(
            provider=provider,
            model=model,
            status="failed",
            response="",

            error_type=type(e).__name__,
            error_category=error_category,
            error_message=str(e),
            user_message=user_message,

            input_tokens=input_tokens,
            output_tokens=0,
            total_tokens=input_tokens,

            estimated_cost=0.0,

            execution_time_ms=round(
                execution_time_ms,
                2,
            ),
        )

    # ------------------------------------------------------------
    # Token Counting
    # ------------------------------------------------------------

    input_tokens = count_tokens(prompt)
    output_tokens = count_tokens(response)
    total_tokens = input_tokens + output_tokens

    # ------------------------------------------------------------
    # Cost Calculation
    # ------------------------------------------------------------

    cost_model_map = {
        "gpt-5.5": "GPT-5.5",
        "gpt-5.4": "GPT-5.4",
        "gpt-5.2": "GPT-5.2",
        "gpt-5.1": "GPT-5.1",
        "gpt-5": "GPT-5",
        "gpt-4.1": "GPT-4.1",
        "gpt-4o": "GPT-4o",
        "gpt-4o-mini": "GPT-4o-mini",
        "claude": "Claude",
        "gemini": "Gemini",
    }

    pricing_model = cost_model_map.get(
        model.strip().lower()
    )

    estimated_cost = 0.0

    if pricing_model:
        cost_results = estimate_cost(
            input_tokens,
            output_tokens,
        )

        for cost in cost_results:
            if cost.model == pricing_model:
                estimated_cost = cost.estimated_total_cost
                break

    # ------------------------------------------------------------
    # Execution Time
    # ------------------------------------------------------------

    execution_time_ms = (
        time.perf_counter() - start_time
    ) * 1000

    # ------------------------------------------------------------
    # Successful Result
    # ------------------------------------------------------------

    return AIExecutionResult(
        provider=provider,
        model=model,
        status="success",
        response=response,

        error_type=None,
        error_category=None,
        error_message=None,
        user_message=None,

        input_tokens=input_tokens,
        output_tokens=output_tokens,
        total_tokens=total_tokens,

        estimated_cost=estimated_cost,

        execution_time_ms=round(
            execution_time_ms,
            2,
        ),
    )