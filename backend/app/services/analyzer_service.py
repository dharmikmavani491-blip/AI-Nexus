
from app.models.task import (
    TaskResponse,
    Analysis,
    Tokens,
    Recommendation,
    PromptStrategy,
)

from app.models.prompt_score import PromptScore
from app.models.model_info import AIModel
from app.models.complexity import Complexity
from app.models.model_router import ModelRouter
from app.models.provider import Provider
from app.models.prompt_compare import PromptCompare
from app.models.execution_plan import ExecutionPlan
from app.models.execution_step import ExecutionStep
from app.models.benchmark import Benchmark
from app.models.ai_capability import AICapability
from app.models.recommendation_engine import RecommendationEngine
from app.models.response_validator import ResponseValidator
from app.models.quality_estimator import QualityEstimator
from app.models.token_saving import TokenSaving
from app.models.decision import Decision
from app.models.optimization_quality import OptimizationQuality

from app.services.ai_execution_service import execute_ai
from app.services.ai_nexus_service import analyze_with_ai_nexus
from app.utils.token_estimator import estimate_tokens
from app.utils.prompt_score import score_prompt
from app.utils.model_comparison import compare_models
from app.utils.cost_estimator import estimate_cost
from app.utils.complexity_analyze import analyze_complexity
from app.utils.prompt_generator import generate_prompts
from app.utils.model_router import route_model
from app.utils.task_classifier import classify_task
from app.utils.provider_selector import select_provider
from app.utils.prompt_compare import compare_prompts
from app.utils.execution_planner import generate_execution_plan
from app.utils.benchmark import get_benchmark
from app.utils.ai_capability import get_ai_capabilities
from app.utils.recommendation_engine import recommendation_engine
from app.utils.response_validator import validate_response
from app.utils.quality_estimator import estimate_quality
from app.utils.prompt_evolution import evolve_prompt
from app.utils.memory_engine import create_memory
from app.utils.token_optimizer import optimize_prompt
from app.utils.token_counter import count_tokens
from app.utils.optimization_quality import check_optimization_quality

from app.services.prompt_history_service import create_prompt_history
from app.services.prompt_optimization_service import build_prompt_optimization
from app.services.prompt_version_service import create_prompt_version
from app.services.prompt_lineage_service import create_prompt_lineage
from app.services.prompt_rollback_service import rollback_prompt
from app.services.token_saving_service import estimate_savings

from app.memory.memory_service import save_memory


def analyze_task(task: str) -> TaskResponse:

    # ============================================================
    # 1. TOKEN ESTIMATION
    # ============================================================

    token_info = estimate_tokens(task)

    input_tokens = count_tokens(task)
    estimated_output = token_info["estimated_output"]
    total = input_tokens + estimated_output
    difficulty = token_info["complexity"]

    # ============================================================
    # 2. COMPLEXITY ANALYSIS
    # ============================================================

    complexity_data = analyze_complexity(task)

    # ============================================================
    # 3. TASK CLASSIFICATION
    # ============================================================

    classification = classify_task(task)

    category = classification["category"]
    domain = classification["domain"]
    technique = classification["technique"]
    reason = classification["reason"]

    # ============================================================
    # 4. PROMPT OPTIMIZATION
    # ============================================================

    optimized_prompt = optimize_prompt(
        task=task,
        category=category,
        difficulty=difficulty,
    )

    optimized_tokens = count_tokens(optimized_prompt)

    prompt_optimization = build_prompt_optimization(
        original_prompt=task,
        optimized_prompt=optimized_prompt,
        category=category,
    )

    optimization_quality = check_optimization_quality(
        original_prompt=task,
        optimized_prompt=optimized_prompt,
    )

    print(
        "OPTIMIZATION QUALITY:",
        optimization_quality,
    )

    # ============================================================
    # 5. PROMPT TEMPLATES
    # ============================================================

    prompt_templates = generate_prompts(
        task=task,
        category=category,
    )

    prompt_comparison = compare_prompts(
        task,
        category,
    )

    # ============================================================
    # 6. UNIFIED MODEL ROUTING
    # ============================================================

    routing = route_model(
        category=category,
        difficulty=difficulty,
    )

    if not routing.get("best_model"):
        raise ValueError(
            f"No AI model available for category: {category}"
        )

    best_model = routing["best_model"]

    best_ai = best_model["name"]

    alternatives = [
        model["name"]
        for model in routing["ranking"]
        if model["name"] != best_ai
    ]

    # ============================================================
    # 7. PROVIDER
    # ============================================================

    provider = select_provider(best_ai)

    # ============================================================
    # 8. MODEL COMPARISON
    # ============================================================

    models = compare_models(category)

    # ============================================================
    # 9. COST ESTIMATION
    # ============================================================

    cost_estimation = estimate_cost(
        input_tokens,
        estimated_output,
    )

    # ============================================================
    # 10. PROMPT SCORE
    # ============================================================

    prompt_data = score_prompt(task)

    # ============================================================
    # 11. EXECUTION PLAN
    # ============================================================

    plan = generate_execution_plan(
        task=task,
        category=category,
    )

    # ============================================================
    # 12. BENCHMARK
    # ============================================================

    benchmark = get_benchmark()

    # ============================================================
    # 13. AI CAPABILITIES
    # ============================================================

    capabilities = get_ai_capabilities()

    # ============================================================
    # 14. RECOMMENDATION ENGINE
    # ============================================================

    engine = recommendation_engine(
        category=category,
        difficulty=difficulty,
    )

    # ============================================================
    # 15. RESPONSE VALIDATION
    # ============================================================

    validation = validate_response(
        task=task,
        response=optimized_prompt,
    )

    # ============================================================
    # 16. QUALITY ESTIMATION
    # ============================================================

    quality = estimate_quality(
        prompt_score=prompt_data["score"],
        response_score=validation["score"],
        complexity=complexity_data["level"],
        model_capability=best_model["score"],
    )

    quality_score = quality["quality_score"]

    # ============================================================
    # 17. PROMPT VERSION
    # ============================================================

    prompt_version = create_prompt_version(
        version=1,
        original_prompt=task,
        optimized_prompt=optimized_prompt,
        quality_score=quality_score,
        model_used=best_ai,
        category=category,
    )

    # ============================================================
    # 18. PROMPT HISTORY
    # ============================================================

    prompt_history = create_prompt_history(
        versions=[prompt_version]
    )

    # ============================================================
    # 19. PROMPT ROLLBACK
    # ============================================================

    prompt_rollback = rollback_prompt(
        prompt_history,
        version=1,
    )

    # ============================================================
    # 20. PROMPT LINEAGE
    # ============================================================

    prompt_lineage = create_prompt_lineage(
        prompt_history.versions
    )

    # ============================================================
    # 21. PROMPT EVOLUTION
    # ============================================================

    evolution = evolve_prompt(
        original_prompt=task,
        optimized_prompt=optimized_prompt,
        quality_before=prompt_data["score"],
        quality_after=quality_score,
        version=1,
    )

    # ============================================================
    # 22. TOKEN SAVING
    # ============================================================

    token_saving = estimate_savings(
        original_tokens=input_tokens,
        optimized_tokens=optimized_tokens,
    )

    # ============================================================
    # 23. FINAL DECISION
    # ============================================================

    decision = Decision(
        recommended_model=provider["model"],
        confidence=best_model["score"],
        reason=routing["reason"],
        estimated_cost=best_model["estimated_cost"],
        estimated_speed=best_model.get(
            "speed",
            provider.get("speed", "Unknown"),
        ),
    )

    # ============================================================
    # 24. AI EXECUTION
    # ============================================================

    if provider["provider"].strip().lower() == "ai nexus":
    
    # --------------------------------------------------------
    # AI Nexus Local Intelligence
    # --------------------------------------------------------
    # No external AI API is called.
    # AI Nexus only performs local analysis/estimation.
        ai_execution = analyze_with_ai_nexus(
        prompt=optimized_prompt,
        estimated_output_tokens=estimated_output,
    )

    else:

    # --------------------------------------------------------
    # External AI Provider Execution
    # --------------------------------------------------------
        ai_execution = execute_ai(
            provider=provider["provider"],
            model=provider["model"],
            prompt=optimized_prompt,
    )

    # ============================================================
    # 25. SAVE MEMORY
    # ============================================================
    #
    # IMPORTANT:
    # Memory is saved AFTER AI execution so that the database
    # receives the actual execution metrics.
    #

    memory_data = create_memory(
        original_prompt=task,
        optimized_prompt=optimized_prompt,
        category=category,
        model_used=ai_execution.model,
        response=ai_execution.response,

        tokens_before=input_tokens,
        tokens_after=optimized_tokens,

        quality_score=quality_score,

        provider=ai_execution.provider,
        input_tokens=ai_execution.input_tokens,
        output_tokens=ai_execution.output_tokens,
        total_tokens=ai_execution.total_tokens,

        execution_status=ai_execution.status,
        execution_cost=ai_execution.estimated_cost,
        execution_time_ms=ai_execution.execution_time_ms,
    )

    try:
        save_memory(memory_data)
    except Exception as e:
        print(f"Memory save failed: {e}")

    # ============================================================
    # 26. FINAL RESPONSE
    # ============================================================

    return TaskResponse(

        task=task,

        # --------------------------------------------------------
        # Analysis
        # --------------------------------------------------------

        analysis=Analysis(
            category=category,
            domain=domain,
            difficulty=difficulty,
        ),

        # --------------------------------------------------------
        # Complexity
        # --------------------------------------------------------

        complexity=Complexity(
            level=complexity_data["level"],
            score=complexity_data["score"],
            reasons=complexity_data["reasons"],
        ),

        # --------------------------------------------------------
        # Tokens
        # --------------------------------------------------------

        tokens=Tokens(
            input=input_tokens,
            estimated_output=estimated_output,
            total=total,
        ),

        # --------------------------------------------------------
        # Recommendation
        # --------------------------------------------------------

        recommendation=Recommendation(
            best_ai=best_ai,
            alternatives=alternatives,
            models=[
                AIModel(**model)
                for model in models
            ],
        ),

        # --------------------------------------------------------
        # Model Router
        # --------------------------------------------------------

        model_router=ModelRouter(
            best_model=AIModel(
                **best_model
            ),
            ranking=[
                AIModel(**model)
                for model in routing["ranking"]
            ],
            reason=routing["reason"],
        ),

        # --------------------------------------------------------
        # Provider
        # --------------------------------------------------------

        provider=Provider(
            **provider
        ),

        # --------------------------------------------------------
        # Prompt Strategy
        # --------------------------------------------------------

        prompt_strategy=PromptStrategy(
            technique=technique,
            reason=reason,
        ),

        # --------------------------------------------------------
        # Prompt Score
        # --------------------------------------------------------

        prompt_score=PromptScore(
            score=prompt_data["score"],
            strengths=prompt_data["strengths"],
            missing=prompt_data["missing"],
            suggestions=prompt_data["suggestions"],
        ),

        # --------------------------------------------------------
        # Cost
        # --------------------------------------------------------

        cost_estimation=cost_estimation,

        # --------------------------------------------------------
        # Optimized Prompt
        # --------------------------------------------------------

        optimized_prompt=optimized_prompt,

        # --------------------------------------------------------
        # Prompt Templates
        # --------------------------------------------------------

        prompt_templates=prompt_templates,

        # --------------------------------------------------------
        # Prompt Comparison
        # --------------------------------------------------------

        prompt_comparison=[
            PromptCompare(**prompt)
            for prompt in prompt_comparison
        ],

        # --------------------------------------------------------
        # Execution Plan
        # --------------------------------------------------------

        execution_plan=ExecutionPlan(
            steps=[
                ExecutionStep(**step)
                for step in plan
            ]
        ),

        # --------------------------------------------------------
        # AI Execution
        # --------------------------------------------------------

        ai_execution=ai_execution,

        # --------------------------------------------------------
        # Benchmark
        # --------------------------------------------------------

        benchmark=[
            Benchmark(**item)
            for item in benchmark
        ],

        # --------------------------------------------------------
        # AI Capabilities
        # --------------------------------------------------------

        ai_capabilities=[
            AICapability(**item)
            for item in capabilities
        ],

        # --------------------------------------------------------
        # Recommendation Engine
        # --------------------------------------------------------

        recommendation_engine=RecommendationEngine(
            best_model=engine["best_model"],
            confidence=engine["confidence"],
            reason=engine["reason"],
        ),

        # --------------------------------------------------------
        # Response Validator
        # --------------------------------------------------------

        response_validator=ResponseValidator(
            valid=validation["valid"],
            score=validation["score"],
            passed_checks=validation["passed_checks"],
            failed_checks=validation["failed_checks"],
            suggestions=validation["suggestions"],
        ),

        # --------------------------------------------------------
        # Quality Estimator
        # --------------------------------------------------------

        quality_estimator=QualityEstimator(
            quality_score=quality_score,
            confidence=quality["confidence"],
            factors=quality["factors"],
            improvements=quality["improvements"],
        ),

        # --------------------------------------------------------
        # Final Decision
        # --------------------------------------------------------

        decision=decision,

        # --------------------------------------------------------
        # Token Saving
        # --------------------------------------------------------

        token_saving=TokenSaving(
            **token_saving
        ),

        # --------------------------------------------------------
        # Optimization Quality
        # --------------------------------------------------------

        optimization_quality=OptimizationQuality(
            **optimization_quality
        ),

        # --------------------------------------------------------
        # Prompt Evolution
        # --------------------------------------------------------

        prompt_evolution=evolution,

        # --------------------------------------------------------
        # Prompt Optimization
        # --------------------------------------------------------

        prompt_optimization=prompt_optimization,

        # --------------------------------------------------------
        # Prompt Version
        # --------------------------------------------------------

        prompt_version=prompt_version,

        # --------------------------------------------------------
        # Prompt History
        # --------------------------------------------------------

        prompt_history=prompt_history,

        # --------------------------------------------------------
        # Prompt Lineage
        # --------------------------------------------------------

        prompt_lineage=prompt_lineage,

        # --------------------------------------------------------
        # Prompt Rollback
        # --------------------------------------------------------

        prompt_rollback=prompt_rollback,
    )

