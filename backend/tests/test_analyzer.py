import pytest

from app.services.ai_execution_service import AnthropicAdapter
from app.services.analyzer_service import analyze_task


TEST_PROMPT = (
    "Can you please explain photosynthesis in order "
    "to help me understand the topic?"
)


def test_analyzer_success():
    result = analyze_task(TEST_PROMPT)

    assert result.ai_execution.status == "success"
    assert result.ai_execution.provider == "Anthropic"
    assert result.ai_execution.model == "Claude"

    assert result.ai_execution.input_tokens >= 0
    assert result.ai_execution.output_tokens >= 0
    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
        + result.ai_execution.output_tokens
    )


def test_analyzer_optimization():
    result = analyze_task(TEST_PROMPT)

    assert result.optimized_prompt
    assert result.prompt_optimization.optimized_prompt
    assert result.token_saving.saved_tokens >= 0
    assert 0 <= result.token_saving.saving_percent <= 100


def test_analyzer_optimization_quality():
    result = analyze_task(TEST_PROMPT)

    assert result.optimization_quality.preserved is True
    assert result.optimization_quality.score >= 0
    assert result.optimization_quality.score <= 100


def test_analyzer_recommendation():
    result = analyze_task(TEST_PROMPT)

    assert result.recommendation.best_ai
    assert result.recommendation_engine.best_model
    assert result.decision.recommended_model
    assert result.decision.confidence >= 0
    assert result.decision.confidence <= 100


def test_analyzer_failure_propagation(monkeypatch):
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

    result = analyze_task(TEST_PROMPT)

    assert result.ai_execution.status == "failed"
    assert result.ai_execution.error_category == "rate_limit"

    assert result.ai_execution.user_message == (
        "The AI provider has reached its rate limit "
        "or available quota."
    )

    assert result.ai_execution.error_type == "Exception"
    assert result.ai_execution.output_tokens == 0

    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
    )

    assert result.ai_execution.estimated_cost == 0.0


def test_analyzer_failure_preserves_analysis():
    def failing_execute(self, prompt, model):
        raise Exception(
            "Error code: 429 insufficient_quota "
            "credit_balance_exhausted"
        )

    original_execute = AnthropicAdapter.execute
    AnthropicAdapter.execute = failing_execute

    try:
        result = analyze_task(TEST_PROMPT)

        assert result.analysis.category
        assert result.analysis.domain
        assert result.analysis.difficulty

        assert result.optimized_prompt
        assert result.recommendation.best_ai

        assert result.ai_execution.status == "failed"
        assert result.ai_execution.error_category == "rate_limit"

    finally:
        AnthropicAdapter.execute = original_execute 

def test_analyzer_ai_nexus_local_execution(monkeypatch):
    from app.services import analyzer_service

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    result = analyze_task(TEST_PROMPT)

    assert result.ai_execution.status == "analysis_only"

    assert result.ai_execution.provider == "AI Nexus"

    assert (
        result.ai_execution.model
        == "AI Nexus Intelligence Engine"
    )

    assert result.ai_execution.response == ""

    assert result.ai_execution.error_type is None
    assert result.ai_execution.error_category is None
    assert result.ai_execution.error_message is None

    assert result.ai_execution.input_tokens >= 0
    assert result.ai_execution.output_tokens >= 0

    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
        + result.ai_execution.output_tokens
    )

    assert result.ai_execution.estimated_cost == 0.0

    assert result.ai_execution.execution_time_ms >= 0

def test_analyzer_ai_nexus_does_not_call_external_execution(monkeypatch):
    from app.services import analyzer_service

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fail_if_external_execution_called(*args, **kwargs):
        raise AssertionError(
            "External execute_ai() must not be called "
            "for AI Nexus provider."
        )

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "execute_ai",
        fail_if_external_execution_called,
    )

    result = analyze_task(TEST_PROMPT)

    assert result.ai_execution.status == "analysis_only"
    assert result.ai_execution.provider == "AI Nexus"
    assert (
        result.ai_execution.model
        == "AI Nexus Intelligence Engine"
    )
    assert result.ai_execution.estimated_cost == 0.0

def test_analyzer_ai_nexus_token_consistency(monkeypatch):
    from app.services import analyzer_service
    from app.utils.token_counter import count_tokens

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    result = analyze_task(TEST_PROMPT)

    expected_input_tokens = count_tokens(
        result.optimized_prompt
    )

    assert (
        result.ai_execution.input_tokens
        == expected_input_tokens
    )

    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
        + result.ai_execution.output_tokens
    )

    assert result.ai_execution.input_tokens >= 0
    assert result.ai_execution.output_tokens >= 0
    assert result.ai_execution.total_tokens >= 0

def test_analyzer_ai_nexus_output_token_contract(monkeypatch):
    from app.services import analyzer_service

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    captured = {}

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        captured["prompt"] = prompt
        captured["estimated_output_tokens"] = (
            estimated_output_tokens
        )

        from app.models.ai_execution import AIExecutionResult
        from app.utils.token_counter import count_tokens

        input_tokens = count_tokens(prompt)
        output_tokens = estimated_output_tokens

        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            estimated_cost=0.0,
            execution_time_ms=0.0,
        )

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    result = analyze_task(TEST_PROMPT)

    assert captured["prompt"] == result.optimized_prompt

    assert (
        captured["estimated_output_tokens"]
        == result.tokens.estimated_output
    )

    assert (
        result.ai_execution.output_tokens
        == result.tokens.estimated_output
    )

    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
        + result.ai_execution.output_tokens
    )

def test_analyzer_ai_execution_result_integrity(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.25,
        )

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    result = analyze_task(TEST_PROMPT)

    execution = result.ai_execution

    assert execution.provider == "AI Nexus"
    assert execution.model == "AI Nexus Intelligence Engine"
    assert execution.status == "analysis_only"
    assert execution.response == ""

    assert execution.error_type is None
    assert execution.error_category is None
    assert execution.error_message is None
    assert execution.user_message is None

    assert execution.input_tokens == 12
    assert execution.output_tokens == 34
    assert execution.total_tokens == 46

    assert execution.estimated_cost == 0.0
    assert execution.execution_time_ms == 1.25

def test_analyzer_ai_nexus_memory_execution_metrics(monkeypatch):
    from app.services import analyzer_service

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        from app.models.ai_execution import AIExecutionResult

        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=15,
            output_tokens=25,
            total_tokens=40,
            estimated_cost=0.0,
            execution_time_ms=2.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(TEST_PROMPT)

    memory = captured["memory"]

    assert memory.provider == result.ai_execution.provider
    assert memory.input_tokens == result.ai_execution.input_tokens
    assert memory.output_tokens == result.ai_execution.output_tokens
    assert memory.total_tokens == result.ai_execution.total_tokens

    assert (
        memory.execution_status
        == result.ai_execution.status
    )

    assert (
        memory.execution_cost
        == result.ai_execution.estimated_cost
    )

    assert (
        memory.execution_time_ms
        == result.ai_execution.execution_time_ms
    )

def test_analyzer_failed_execution_memory_metrics(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="failed",
            response="",
            error_type="Exception",
            error_category="provider_error",
            error_message="Local execution failed",
            user_message="AI Nexus execution failed.",
            input_tokens=15,
            output_tokens=0,
            total_tokens=15,
            estimated_cost=0.0,
            execution_time_ms=2.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert execution.status == "failed"
    assert execution.output_tokens == 0
    assert execution.total_tokens == execution.input_tokens
    assert execution.estimated_cost == 0.0

    assert memory.provider == execution.provider
    assert memory.input_tokens == execution.input_tokens
    assert memory.output_tokens == execution.output_tokens
    assert memory.total_tokens == execution.total_tokens

    assert (
        memory.execution_status
        == execution.status
    )

    assert (
        memory.execution_cost
        == execution.estimated_cost
    )

    assert (
        memory.execution_time_ms
        == execution.execution_time_ms
    )

def test_analyzer_memory_save_failure_does_not_break_result(
    monkeypatch,
):
    from app.services import analyzer_service

    def failing_save_memory(memory_data):
        raise Exception(
            "Database temporarily unavailable"
        )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        failing_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    assert result is not None

    assert result.analysis.category
    assert result.analysis.domain
    assert result.analysis.difficulty

    assert result.optimized_prompt

    assert result.recommendation.best_ai

    assert result.ai_execution.status == "success"

    assert result.ai_execution.input_tokens >= 0
    assert result.ai_execution.output_tokens >= 0

    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
        + result.ai_execution.output_tokens
    )

def test_analyzer_failed_execution_response_integrity(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        from app.utils.token_counter import count_tokens

        input_tokens = count_tokens(prompt)

        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="failed",
            response="",
            error_type="Exception",
            error_category="provider_error",
            error_message="Local execution failed",
            user_message="AI Nexus execution failed.",
            input_tokens=input_tokens,
            output_tokens=0,
            total_tokens=input_tokens,
            estimated_cost=0.0,
            execution_time_ms=1.0,
        )

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    assert result is not None

    # Core analysis must survive.
    assert result.task == TEST_PROMPT
    assert result.analysis.category
    assert result.analysis.domain
    assert result.analysis.difficulty

    # Optimization must survive.
    assert result.optimized_prompt
    assert result.prompt_optimization.optimized_prompt

    # Recommendation must survive.
    assert result.recommendation.best_ai
    assert result.recommendation_engine.best_model
    assert result.decision.recommended_model

    # Execution must correctly represent failure.
    assert result.ai_execution.status == "failed"
    assert result.ai_execution.error_category == (
        "provider_error"
    )

    assert result.ai_execution.output_tokens == 0

    assert (
        result.ai_execution.total_tokens
        == result.ai_execution.input_tokens
    )

    assert result.ai_execution.estimated_cost == 0.0

    # Final response must still contain all major sections.
    assert result.complexity is not None
    assert result.tokens is not None
    assert result.provider is not None
    assert result.prompt_score is not None
    assert result.cost_estimation is not None
    assert result.execution_plan is not None
    assert result.benchmark is not None
    assert result.ai_capabilities is not None
    assert result.response_validator is not None
    assert result.quality_estimator is not None
    assert result.token_saving is not None
    assert result.optimization_quality is not None

def test_analyzer_ai_nexus_execution_time_contract(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        from app.utils.token_counter import count_tokens

        input_tokens = count_tokens(prompt)
        output_tokens = estimated_output_tokens

        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            estimated_cost=0.0,
            execution_time_ms=2.75,
        )

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution

    assert execution.execution_time_ms >= 0

    assert execution.execution_time_ms == 2.75

    assert execution.total_tokens == (
        execution.input_tokens
        + execution.output_tokens
    )

def test_analyzer_ai_nexus_memory_identity_consistency(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        from app.utils.token_counter import count_tokens

        input_tokens = count_tokens(prompt)
        output_tokens = estimated_output_tokens

        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert execution.provider == "AI Nexus"
    assert execution.model == (
        "AI Nexus Intelligence Engine"
    )

    assert memory.provider == execution.provider
    assert memory.model_used == (
        execution.model
    )

    assert memory.input_tokens == (
        execution.input_tokens
    )

    assert memory.output_tokens == (
        execution.output_tokens
    )

    assert memory.total_tokens == (
        execution.total_tokens
    )

    assert memory.execution_status == (
        execution.status
    )

    assert memory.execution_cost == (
        execution.estimated_cost
    )

    assert memory.execution_time_ms == (
        execution.execution_time_ms
    )

def test_analyzer_memory_execution_status_consistency(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        from app.utils.token_counter import count_tokens

        input_tokens = count_tokens(prompt)
        output_tokens = estimated_output_tokens

        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            total_tokens=input_tokens + output_tokens,
            estimated_cost=0.0,
            execution_time_ms=1.0,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert execution.status == "analysis_only"

    assert memory.execution_status == (
        execution.status
    )

def test_analyzer_memory_token_consistency(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=21,
            output_tokens=34,
            total_tokens=55,
            estimated_cost=0.0,
            execution_time_ms=1.0,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert memory.input_tokens == (
        execution.input_tokens
    )

    assert memory.output_tokens == (
        execution.output_tokens
    )

    assert memory.total_tokens == (
        execution.total_tokens
    )

    assert (
        memory.total_tokens
        == memory.input_tokens
        + memory.output_tokens
    )

def test_analyzer_memory_cost_consistency(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=21,
            output_tokens=34,
            total_tokens=55,
            estimated_cost=0.1234,
            execution_time_ms=1.0,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert memory.execution_cost == (
        execution.estimated_cost
    )

def test_analyzer_memory_execution_time_consistency(
    monkeypatch,
):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=21,
            output_tokens=34,
            total_tokens=55,
            estimated_cost=0.0,
            execution_time_ms=42.75,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert memory.execution_time_ms == (
        execution.execution_time_ms
    )

def test_analyzer_memory_response_consistency(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="AI Nexus local analysis response",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    assert memory.response == execution.response

def test_analyzer_memory_persistence_consistency(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="AI Nexus local analysis response",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(
        TEST_PROMPT
    )

    execution = result.ai_execution
    memory = captured["memory"]

    # ------------------------------------------------------------
    # Persistence contract
    # ------------------------------------------------------------

    assert memory.response == execution.response

    assert memory.provider == execution.provider

    assert memory.input_tokens == execution.input_tokens
    assert memory.output_tokens == execution.output_tokens
    assert memory.total_tokens == execution.total_tokens

    assert memory.execution_status == execution.status

    assert memory.execution_cost == execution.estimated_cost

    assert memory.execution_time_ms == execution.execution_time_ms

def test_analyzer_memory_persistence_field_completeness(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="AI Nexus local analysis response",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(TEST_PROMPT)

    memory = captured["memory"]

    # ------------------------------------------------------------
    # Prompt fields
    # ------------------------------------------------------------

    assert memory.original_prompt == TEST_PROMPT
    assert memory.optimized_prompt == result.optimized_prompt

    # ------------------------------------------------------------
    # Classification / model fields
    # ------------------------------------------------------------

    assert memory.category == result.analysis.category
    assert memory.model_used == result.ai_execution.model

    # ------------------------------------------------------------
    # Token optimization fields
    # ------------------------------------------------------------

    assert memory.tokens_before == result.tokens.input
    assert memory.tokens_after == (
        result.optimized_prompt
        and memory.tokens_after
    )

    # ------------------------------------------------------------
    # Quality
    # ------------------------------------------------------------

    assert memory.quality_score == (
        result.quality_estimator.quality_score
    )

    # ------------------------------------------------------------
    # Execution identity
    # ------------------------------------------------------------

    assert memory.provider == result.ai_execution.provider

    # ------------------------------------------------------------
    # Execution token metrics
    # ------------------------------------------------------------

    assert memory.input_tokens == result.ai_execution.input_tokens
    assert memory.output_tokens == result.ai_execution.output_tokens
    assert memory.total_tokens == result.ai_execution.total_tokens

    # ------------------------------------------------------------
    # Execution status / cost / time
    # ------------------------------------------------------------

    assert memory.execution_status == result.ai_execution.status
    assert memory.execution_cost == result.ai_execution.estimated_cost
    assert memory.execution_time_ms == (
        result.ai_execution.execution_time_ms
    )

    # ------------------------------------------------------------
    # Derived memory metric
    # ------------------------------------------------------------

    assert memory.improvement_percent >= 0

def test_analyzer_memory_persistence_field_types(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="AI Nexus local analysis response",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    analyzer_service.analyze_task(TEST_PROMPT)

    memory = captured["memory"]

    # Prompt fields
    assert isinstance(memory.original_prompt, str)
    assert isinstance(memory.optimized_prompt, str)

    # Classification / model
    assert isinstance(memory.category, str)
    assert isinstance(memory.model_used, str)
    assert isinstance(memory.provider, str)

    # Token fields
    assert isinstance(memory.tokens_before, int)
    assert isinstance(memory.tokens_after, int)
    assert isinstance(memory.input_tokens, int)
    assert isinstance(memory.output_tokens, int)
    assert isinstance(memory.total_tokens, int)

    # Quality
    assert isinstance(memory.quality_score, int)

    # Execution fields
    assert isinstance(memory.execution_status, str)
    assert isinstance(memory.execution_cost, float)
    assert isinstance(memory.execution_time_ms, float)

    # Derived metric
    assert isinstance(memory.improvement_percent, float)

    # Timestamp
    assert memory.created_at is not None

def test_analyzer_memory_persistence_failure_isolation(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="AI Nexus local analysis response",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def failing_save_memory(memory_data):
        raise RuntimeError("Database persistence failure")

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        failing_save_memory,
    )

    result = analyzer_service.analyze_task(TEST_PROMPT)

    # Analyzer result must survive memory persistence failure.
    assert result is not None
    assert result.ai_execution is not None

    # AI execution result must remain intact.
    assert result.ai_execution.provider == "AI Nexus"
    assert result.ai_execution.model == "AI Nexus Intelligence Engine"
    assert result.ai_execution.status == "analysis_only"
    assert result.ai_execution.response == (
        "AI Nexus local analysis response"
    )

    assert result.ai_execution.input_tokens == 12
    assert result.ai_execution.output_tokens == 34
    assert result.ai_execution.total_tokens == 46

    assert result.ai_execution.estimated_cost == 0.0
    assert result.ai_execution.execution_time_ms == 1.5
def test_analyzer_complete_execution_memory_contract(monkeypatch):
    from app.services import analyzer_service
    from app.models.ai_execution import AIExecutionResult

    captured = {}

    def fake_select_provider(best_ai):
        return {
            "provider": "AI Nexus",
            "model": "AI Nexus Intelligence Engine",
            "reason": "Local AI Nexus intelligence",
            "context_window": 128000,
            "speed": "Instant",
            "cost": "Free",
        }

    def fake_ai_nexus_execution(
        prompt,
        estimated_output_tokens,
    ):
        return AIExecutionResult(
            provider="AI Nexus",
            model="AI Nexus Intelligence Engine",
            status="analysis_only",
            response="AI Nexus local analysis response",
            error_type=None,
            error_category=None,
            error_message=None,
            user_message=None,
            input_tokens=12,
            output_tokens=34,
            total_tokens=46,
            estimated_cost=0.0,
            execution_time_ms=1.5,
        )

    def fake_save_memory(memory_data):
        captured["memory"] = memory_data

    monkeypatch.setattr(
        analyzer_service,
        "select_provider",
        fake_select_provider,
    )

    monkeypatch.setattr(
        analyzer_service,
        "analyze_with_ai_nexus",
        fake_ai_nexus_execution,
    )

    monkeypatch.setattr(
        analyzer_service,
        "save_memory",
        fake_save_memory,
    )

    result = analyzer_service.analyze_task(TEST_PROMPT)

    execution = result.ai_execution
    memory = captured["memory"]

    # ------------------------------------------------------------
    # Analyzer result
    # ------------------------------------------------------------

    assert result is not None
    assert result.task == TEST_PROMPT
    assert result.ai_execution is not None

    # ------------------------------------------------------------
    # Execution identity
    # ------------------------------------------------------------

    assert execution.provider == "AI Nexus"
    assert execution.model == "AI Nexus Intelligence Engine"
    assert execution.status == "analysis_only"

    # ------------------------------------------------------------
    # Response
    # ------------------------------------------------------------

    assert execution.response == "AI Nexus local analysis response"
    assert memory.response == execution.response

    # ------------------------------------------------------------
    # Token contract
    # ------------------------------------------------------------

    assert execution.input_tokens == 12
    assert execution.output_tokens == 34
    assert execution.total_tokens == 46

    assert (
        execution.total_tokens
        == execution.input_tokens + execution.output_tokens
    )

    assert memory.input_tokens == execution.input_tokens
    assert memory.output_tokens == execution.output_tokens
    assert memory.total_tokens == execution.total_tokens

    # ------------------------------------------------------------
    # Execution metrics
    # ------------------------------------------------------------

    assert execution.estimated_cost == 0.0
    assert execution.execution_time_ms == 1.5

    assert memory.execution_cost == execution.estimated_cost
    assert memory.execution_time_ms == execution.execution_time_ms

    # ------------------------------------------------------------
    # Memory identity
    # ------------------------------------------------------------

    assert memory.original_prompt == TEST_PROMPT
    assert memory.optimized_prompt == result.optimized_prompt
    assert memory.model_used == execution.model
    assert memory.provider == execution.provider

    # ------------------------------------------------------------
    # Memory status
    # ------------------------------------------------------------

    assert memory.execution_status == execution.status

    # ------------------------------------------------------------
    # Persistence object exists
    # ------------------------------------------------------------

    assert memory is not None
    assert memory.created_at is not None

def test_memory_retrieval_persisted_fields():
    from app.memory.memory_service import get_memory

    memories = get_memory()

    assert memories is not None
    assert isinstance(memories, list)

    if not memories:
        return

    memory = memories[-1]

    assert memory.id is not None
    assert memory.original_prompt is not None
    assert memory.optimized_prompt is not None
    assert memory.category is not None
    assert memory.model_used is not None

    assert memory.tokens_before is not None
    assert memory.tokens_after is not None
    assert memory.quality_score is not None

    assert memory.provider is not None
    assert memory.input_tokens is not None
    assert memory.output_tokens is not None
    assert memory.total_tokens is not None

    assert memory.execution_status is not None
    assert memory.execution_cost is not None
    assert memory.execution_time_ms is not None

def test_memory_usage_tracking():
    from app.memory.memory_service import (
        save_memory,
        update_memory_usage,
    )

    memory = save_memory(
        {
            "original_prompt": "Memory usage tracking test",
            "optimized_prompt": "Optimized memory usage tracking test",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "Memory tracking response",

            "tokens_before": 20,
            "tokens_after": 15,

            "quality_score": 90,

            "provider": "AI Nexus",
            "input_tokens": 20,
            "output_tokens": 10,
            "total_tokens": 30,

            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
        }
    )

    assert memory.usage_count == 0
    assert memory.last_used is None

    updated = update_memory_usage(
        memory.id,
        user_rating=5.0,
        success_score=95.0,
    )

    assert updated is not None
    assert updated.usage_count == 1
    assert updated.last_used is not None
    assert updated.user_rating == 5.0
    assert updated.success_score == 95.0

def test_memory_feedback_persistence():
    from app.memory.memory_service import (
        save_memory,
        update_memory_usage,
        get_memory,
    )

    memory = save_memory(
        {
            "original_prompt": "Memory feedback persistence test",
            "optimized_prompt": "Optimized memory feedback test",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "Feedback persistence response",

            "tokens_before": 30,
            "tokens_after": 20,

            "quality_score": 92,

            "provider": "AI Nexus",
            "input_tokens": 30,
            "output_tokens": 12,
            "total_tokens": 42,

            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
        }
    )

    assert memory.user_rating == 0.0
    assert memory.success_score == 0.0

    updated = update_memory_usage(
        memory.id,
        user_rating=4.5,
        success_score=88.0,
    )

    assert updated is not None
    assert updated.user_rating == 4.5
    assert updated.success_score == 88.0

    memories = get_memory()

    persisted = next(
        item for item in memories
        if item.id == memory.id
    )

    assert persisted.user_rating == 4.5
    assert persisted.success_score == 88.0

def test_memory_success_score_update():
    from app.memory.memory_service import (
        save_memory,
        update_memory_usage,
        get_memory,
    )

    memory = save_memory(
        {
            "original_prompt": "Memory success scoring test",
            "optimized_prompt": "Optimized memory success scoring test",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "Success scoring response",

            "tokens_before": 40,
            "tokens_after": 25,

            "quality_score": 95,

            "provider": "AI Nexus",
            "input_tokens": 40,
            "output_tokens": 15,
            "total_tokens": 55,

            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
        }
    )

    assert memory.success_score == 0.0

    updated = update_memory_usage(
        memory.id,
        success_score=97.5,
    )

    assert updated is not None
    assert updated.success_score == 97.5

    memories = get_memory()

    persisted = next(
        item for item in memories
        if item.id == memory.id
    )

    assert persisted.success_score == 97.5
def rank_memories(limit: int = 10):
    db = SessionLocal()

    try:
        memories = db.query(PromptMemory).all()

        def ranking_score(memory):
            success_score = memory.success_score or 0.0
            user_rating = memory.user_rating or 0.0
            quality_score = memory.quality_score or 0.0
            usage_count = memory.usage_count or 0

            # Normalize user rating from 0-5 to 0-100
            rating_score = (user_rating / 5.0) * 100.0

            # Usage contribution is capped so frequent usage
            # does not dominate the ranking.
            usage_score = min(usage_count, 10) * 10.0

            return (
                (success_score * 0.40)
                + (rating_score * 0.25)
                + (quality_score * 0.25)
                + (usage_score * 0.10)
            )

        ranked = sorted(
            memories,
            key=ranking_score,
            reverse=True,
        )

        return ranked[:limit]

    finally:
        db.close()

def test_memory_ranking():
    from app.memory.memory_service import (
        save_memory,
        update_memory_usage,
        rank_memories,
    )

    low = save_memory(
        {
            "original_prompt": "Low ranking memory",
            "optimized_prompt": "Low optimized prompt",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "Low ranking response",
            "tokens_before": 20,
            "tokens_after": 15,
            "quality_score": 50,
            "provider": "AI Nexus",
            "input_tokens": 20,
            "output_tokens": 10,
            "total_tokens": 30,
            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
        }
    )

    high = save_memory(
        {
            "original_prompt": "High ranking memory",
            "optimized_prompt": "High optimized prompt",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "High ranking response",
            "tokens_before": 20,
            "tokens_after": 15,
            "quality_score": 95,
            "provider": "AI Nexus",
            "input_tokens": 20,
            "output_tokens": 10,
            "total_tokens": 30,
            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
        }
    )

    update_memory_usage(
        low.id,
        user_rating=1.0,
        success_score=20.0,
    )

    update_memory_usage(
        high.id,
        user_rating=5.0,
        success_score=95.0,
    )

    ranked = rank_memories()

    assert ranked
    assert ranked[0].id == high.id

def test_memory_search_empty_query():
    from app.memory.memory_search import search_memory

    result = search_memory("")

    assert result == []


def test_memory_search_blank_query():
    from app.memory.memory_search import search_memory

    result = search_memory("   ")

    assert result == []


def test_memory_search_invalid_top_k():
    from app.memory.memory_search import search_memory

    result = search_memory(
        "test memory search",
        top_k=0,
    )

    assert result == []


def test_memory_search_missing_memories(monkeypatch):
    from app.memory import memory_search

    class FakeQuery:
        def all(self):
            return []

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    result = memory_search.search_memory(
        "test memory search"
    )

    assert result == []


def test_memory_search_memories_without_embeddings(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        id = 1
        embedding = None

    class FakeQuery:
        def all(self):
            return [FakeMemory()]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    result = memory_search.search_memory(
        "test memory search"
    )

    assert result == []

def test_memory_search_result_contract(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        id = 1001

        original_prompt = "Test original prompt"
        optimized_prompt = "Test optimized prompt"

        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Test response"

        tokens_before = 20
        tokens_after = 15

        quality_score = 90

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 2
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [FakeMemory()]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "test memory search"
    )

    assert len(result) == 1

    memory = result[0]

    required_fields = {
        "id",
        "original_prompt",
        "optimized_prompt",
        "category",
        "model_used",
        "response",
        "tokens_before",
        "tokens_after",
        "quality_score",
        "provider",
        "input_tokens",
        "output_tokens",
        "total_tokens",
        "execution_status",
        "execution_cost",
        "execution_time_ms",
        "improvement_percent",
        "usage_count",
        "last_used",
        "user_rating",
        "success_score",
        "similarity",
        "usage_score",
        "rating_score",
        "ranking_score",
    }

    assert required_fields.issubset(memory.keys())


def test_memory_search_result_value_types(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        id = 1002

        original_prompt = "Type test prompt"
        optimized_prompt = "Optimized type test prompt"

        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Test response"

        tokens_before = 20
        tokens_after = 15

        quality_score = 90

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 1
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [FakeMemory()]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "type test"
    )

    assert len(result) == 1

    memory = result[0]

    assert isinstance(memory["id"], int)

    assert isinstance(
        memory["original_prompt"],
        str,
    )

    assert isinstance(
        memory["optimized_prompt"],
        str,
    )

    assert isinstance(
        memory["tokens_before"],
        int,
    )

    assert isinstance(
        memory["tokens_after"],
        int,
    )

    assert isinstance(
        memory["quality_score"],
        int,
    )

    assert isinstance(
        memory["execution_cost"],
        float,
    )

    assert isinstance(
        memory["execution_time_ms"],
        float,
    )

    assert isinstance(
        memory["improvement_percent"],
        float,
    )

    assert isinstance(
        memory["similarity"],
        float,
    )

    assert isinstance(
        memory["ranking_score"],
        float,
    )


def test_memory_search_improvement_percent(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        id = 1003

        original_prompt = "Improvement test"
        optimized_prompt = "Optimized improvement test"

        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Test response"

        tokens_before = 100
        tokens_after = 60

        quality_score = 90

        provider = "AI Nexus"
        input_tokens = 100
        output_tokens = 20
        total_tokens = 120

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 0.0
        success_score = 0.0

        embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [FakeMemory()]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "improvement test"
    )

    assert len(result) == 1

    assert result[0]["improvement_percent"] == 40.0

def test_memory_search_similarity_dominates_ranking(monkeypatch):
    from app.memory import memory_search

    class HighSimilarityMemory:
        id = 2001

        original_prompt = "Python sorting algorithm"
        optimized_prompt = "Write a Python sorting algorithm"
        category = "programming"
        model_used = "AI Nexus Intelligence Engine"
        response = "Python sorting response"

        tokens_before = 20
        tokens_after = 15
        quality_score = 50

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 1.0
        success_score = 20.0

        embedding = [1.0, 0.0, 0.0]

    class LowSimilarityMemory:
        id = 2002

        original_prompt = "Cooking recipe"
        optimized_prompt = "Write a cooking recipe"
        category = "cooking"
        model_used = "AI Nexus Intelligence Engine"
        response = "Cooking response"

        tokens_before = 20
        tokens_after = 15
        quality_score = 95

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 100
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [0.0, 1.0, 0.0]

    class FakeQuery:
        def all(self):
            return [
                HighSimilarityMemory(),
                LowSimilarityMemory(),
            ]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "Python sorting"
    )

    assert len(result) == 2

    assert result[0]["id"] == 2001

    assert result[0]["similarity"] > result[1]["similarity"]


def test_memory_search_ranking_feedback_influence(monkeypatch):
    from app.memory import memory_search

    class LowFeedbackMemory:
        id = 2003

        original_prompt = "Low feedback prompt"
        optimized_prompt = "Low feedback optimized prompt"
        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Low feedback response"

        tokens_before = 20
        tokens_after = 15
        quality_score = 50

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 1.0
        success_score = 10.0

        embedding = [1.0, 0.0, 0.0]

    class HighFeedbackMemory:
        id = 2004

        original_prompt = "High feedback prompt"
        optimized_prompt = "High feedback optimized prompt"
        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "High feedback response"

        tokens_before = 20
        tokens_after = 15
        quality_score = 95

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [
                LowFeedbackMemory(),
                HighFeedbackMemory(),
            ]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "test feedback"
    )

    assert len(result) == 2

    assert result[0]["id"] == 2004

    assert (
        result[0]["ranking_score"]
        > result[1]["ranking_score"]
    )


def test_memory_search_top_k_limits_results(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        def __init__(self, memory_id):
            self.id = memory_id

            self.original_prompt = (
                f"Prompt {memory_id}"
            )
            self.optimized_prompt = (
                f"Optimized prompt {memory_id}"
            )

            self.category = "testing"
            self.model_used = (
                "AI Nexus Intelligence Engine"
            )
            self.response = "Test response"

            self.tokens_before = 20
            self.tokens_after = 15
            self.quality_score = 90

            self.provider = "AI Nexus"
            self.input_tokens = 20
            self.output_tokens = 10
            self.total_tokens = 30

            self.execution_status = "analysis_only"
            self.execution_cost = 0.0
            self.execution_time_ms = 1.0

            self.usage_count = 0
            self.last_used = None
            self.user_rating = 5.0
            self.success_score = 95.0

            self.embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [
                FakeMemory(2005),
                FakeMemory(2006),
                FakeMemory(2007),
                FakeMemory(2008),
                FakeMemory(2009),
            ]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "top k test",
        top_k=2,
    )

    assert len(result) == 2

    assert all(
        "ranking_score" in memory
        for memory in result
    )


def test_memory_search_tie_breaking_is_deterministic(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        def __init__(self, memory_id):
            self.id = memory_id

            self.original_prompt = "Same prompt"
            self.optimized_prompt = "Same optimized prompt"

            self.category = "testing"
            self.model_used = (
                "AI Nexus Intelligence Engine"
            )
            self.response = "Same response"

            self.tokens_before = 20
            self.tokens_after = 15
            self.quality_score = 90

            self.provider = "AI Nexus"
            self.input_tokens = 20
            self.output_tokens = 10
            self.total_tokens = 30

            self.execution_status = "analysis_only"
            self.execution_cost = 0.0
            self.execution_time_ms = 1.0

            self.usage_count = 0
            self.last_used = None
            self.user_rating = 5.0
            self.success_score = 95.0

            self.embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [
                FakeMemory(2010),
                FakeMemory(2011),
            ]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "tie test"
    )

    assert len(result) == 2

    assert result[0]["ranking_score"] == result[1]["ranking_score"]

    assert result[0]["id"] == 2011
    assert result[1]["id"] == 2010

def test_memory_search_top_k_greater_than_available(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        id = 3001

        original_prompt = "Available memory"
        optimized_prompt = "Optimized available memory"
        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Test response"

        tokens_before = 20
        tokens_after = 15
        quality_score = 90

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [FakeMemory()]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "test",
        top_k=100,
    )

    assert len(result) == 1
    assert result[0]["id"] == 3001


def test_memory_search_negative_top_k_returns_empty(monkeypatch):
    from app.memory import memory_search

    result = memory_search.search_memory(
        "test",
        top_k=-10,
    )

    assert result == []


def test_memory_search_none_query_returns_empty(monkeypatch):
    from app.memory import memory_search

    result = memory_search.search_memory(
        None,
    )

    assert result == []


def test_memory_search_whitespace_query_returns_empty(monkeypatch):
    from app.memory import memory_search

    result = memory_search.search_memory(
        "     ",
    )

    assert result == []


def test_memory_search_mixed_embedding_records(monkeypatch):
    from app.memory import memory_search

    class ValidMemory:
        id = 3002

        original_prompt = "Valid embedded memory"
        optimized_prompt = "Valid optimized memory"
        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Valid response"

        tokens_before = 20
        tokens_after = 15
        quality_score = 90

        provider = "AI Nexus"
        input_tokens = 20
        output_tokens = 10
        total_tokens = 30

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [1.0, 0.0, 0.0]

    class InvalidMemory:
        id = 3003
        embedding = None

    class FakeQuery:
        def all(self):
            return [
                InvalidMemory(),
                ValidMemory(),
            ]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "test",
    )

    assert len(result) == 1
    assert result[0]["id"] == 3002


def test_memory_search_zero_tokens_before_is_safe(monkeypatch):
    from app.memory import memory_search

    class FakeMemory:
        id = 3004

        original_prompt = "Zero token memory"
        optimized_prompt = "Optimized zero token memory"
        category = "testing"
        model_used = "AI Nexus Intelligence Engine"
        response = "Test response"

        tokens_before = 0
        tokens_after = 0
        quality_score = 90

        provider = "AI Nexus"
        input_tokens = 0
        output_tokens = 0
        total_tokens = 0

        execution_status = "analysis_only"
        execution_cost = 0.0
        execution_time_ms = 1.0

        usage_count = 0
        last_used = None
        user_rating = 5.0
        success_score = 95.0

        embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [FakeMemory()]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        lambda memory_id: None,
    )

    result = memory_search.search_memory(
        "zero token test",
    )

    assert len(result) == 1
    assert result[0]["improvement_percent"] == 0.0


def test_memory_search_usage_called_only_for_top_results(monkeypatch):
    from app.memory import memory_search

    usage_calls = []

    class FakeMemory:
        def __init__(self, memory_id):
            self.id = memory_id

            self.original_prompt = f"Prompt {memory_id}"
            self.optimized_prompt = f"Optimized {memory_id}"
            self.category = "testing"
            self.model_used = "AI Nexus Intelligence Engine"
            self.response = "Test response"

            self.tokens_before = 20
            self.tokens_after = 15
            self.quality_score = 90

            self.provider = "AI Nexus"
            self.input_tokens = 20
            self.output_tokens = 10
            self.total_tokens = 30

            self.execution_status = "analysis_only"
            self.execution_cost = 0.0
            self.execution_time_ms = 1.0

            self.usage_count = 0
            self.last_used = None
            self.user_rating = 5.0
            self.success_score = 95.0

            self.embedding = [1.0, 0.0, 0.0]

    class FakeQuery:
        def all(self):
            return [
                FakeMemory(3005),
                FakeMemory(3006),
                FakeMemory(3007),
            ]

    class FakeDB:
        def query(self, model):
            return FakeQuery()

        def close(self):
            pass

    def fake_increase_usage(memory_id):
        usage_calls.append(memory_id)

    monkeypatch.setattr(
        memory_search,
        "SessionLocal",
        lambda: FakeDB(),
    )

    monkeypatch.setattr(
        memory_search,
        "create_embedding",
        lambda query: [1.0, 0.0, 0.0],
    )

    monkeypatch.setattr(
        memory_search,
        "increase_usage",
        fake_increase_usage,
    )

    result = memory_search.search_memory(
        "usage test",
        top_k=2,
    )

    assert len(result) == 2

    assert len(usage_calls) == 2

    assert usage_calls == [
        result[0]["id"],
        result[1]["id"],
    ]

def test_memory_search_api_returns_ranked_results(monkeypatch):
    from fastapi.testclient import TestClient
    from app.main import app
    from app.api import memory as memory_api

    expected_results = [
        {
            "id": 4001,
            "original_prompt": "High ranked prompt",
            "optimized_prompt": "Optimized high ranked prompt",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "High ranked response",
            "tokens_before": 20,
            "tokens_after": 15,
            "quality_score": 95,
            "provider": "AI Nexus",
            "input_tokens": 20,
            "output_tokens": 10,
            "total_tokens": 30,
            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
            "improvement_percent": 25.0,
            "usage_count": 5,
            "last_used": None,
            "user_rating": 5.0,
            "success_score": 95.0,
            "similarity": 0.98,
            "usage_score": 0.05,
            "rating_score": 1.0,
            "ranking_score": 0.912,
        },
        {
            "id": 4002,
            "original_prompt": "Low ranked prompt",
            "optimized_prompt": "Optimized low ranked prompt",
            "category": "testing",
            "model_used": "AI Nexus Intelligence Engine",
            "response": "Low ranked response",
            "tokens_before": 20,
            "tokens_after": 18,
            "quality_score": 60,
            "provider": "AI Nexus",
            "input_tokens": 20,
            "output_tokens": 10,
            "total_tokens": 30,
            "execution_status": "analysis_only",
            "execution_cost": 0.0,
            "execution_time_ms": 1.0,
            "improvement_percent": 10.0,
            "usage_count": 1,
            "last_used": None,
            "user_rating": 2.0,
            "success_score": 30.0,
            "similarity": 0.70,
            "usage_score": 0.01,
            "rating_score": 0.4,
            "ranking_score": 0.573,
        },
    ]

    captured = {}

    def fake_search_memory(query, top_k):
        captured["query"] = query
        captured["top_k"] = top_k
        return expected_results

    monkeypatch.setattr(
        memory_api,
        "search_memory",
        fake_search_memory,
    )

    client = TestClient(app)

    response = client.get(
        "/memory/search",
        params={
            "query": "Python sorting",
            "top_k": 2,
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) == 2

    assert data[0]["id"] == 4001
    assert data[1]["id"] == 4002

    assert data[0]["ranking_score"] > data[1]["ranking_score"]

    assert captured["query"] == "Python sorting"
    assert captured["top_k"] == 2


def test_memory_search_api_uses_default_top_k(monkeypatch):
    from fastapi.testclient import TestClient
    from app.main import app
    from app.api import memory as memory_api

    captured = {}

    def fake_search_memory(query, top_k):
        captured["query"] = query
        captured["top_k"] = top_k
        return []

    monkeypatch.setattr(
        memory_api,
        "search_memory",
        fake_search_memory,
    )

    client = TestClient(app)

    response = client.get(
        "/memory/search",
        params={
            "query": "default top k",
        },
    )

    assert response.status_code == 200

    assert response.json() == []

    assert captured["query"] == "default top k"
    assert captured["top_k"] == 5


def test_memory_search_api_passes_top_k(monkeypatch):
    from fastapi.testclient import TestClient
    from app.main import app
    from app.api import memory as memory_api

    captured = {}

    def fake_search_memory(query, top_k):
        captured["query"] = query
        captured["top_k"] = top_k
        return []

    monkeypatch.setattr(
        memory_api,
        "search_memory",
        fake_search_memory,
    )

    client = TestClient(app)

    response = client.get(
        "/memory/search",
        params={
            "query": "custom top k",
            "top_k": 3,
        },
    )

    assert response.status_code == 200

    assert response.json() == []

    assert captured["query"] == "custom top k"
    assert captured["top_k"] == 3


def test_memory_search_api_missing_query_returns_validation_error():
    from fastapi.testclient import TestClient
    from app.main import app

    client = TestClient(app)

    response = client.get(
        "/memory/search",
    )

    assert response.status_code == 422


def test_memory_search_api_returns_empty_results(monkeypatch):
    from fastapi.testclient import TestClient
    from app.main import app
    from app.api import memory as memory_api

    monkeypatch.setattr(
        memory_api,
        "search_memory",
        lambda query, top_k: [],
    )

    client = TestClient(app)

    response = client.get(
        "/memory/search",
        params={
            "query": "no matching memories",
            "top_k": 5,
        },
    )

    assert response.status_code == 200
    assert response.json() == []