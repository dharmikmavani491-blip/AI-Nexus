from pydantic import BaseModel
from typing import List, Dict

from app.models.cost import ModelCost
from app.models.prompt_score import PromptScore
from app.models.model_info import AIModel
from app.models.complexity import Complexity
from app.models.model_router import ModelRouter
from app.models.provider import Provider
from app.models.prompt_compare import PromptCompare
from app.models.execution_plan import ExecutionPlan
from app.models.ai_execution import AIExecutionResult
from app.models.benchmark import Benchmark
from app.models.ai_capability import AICapability
from app.models.recommendation_engine import RecommendationEngine
from app.models.response_validator import ResponseValidator
from app.models.quality_estimator import QualityEstimator
from app.models.prompt_template import PromptTemplate
from app.models.prompt_evolution import PromptEvolution
from app.models.prompt_optimization import PromptOptimization
from app.models.prompt_version import PromptVersion
from app.models.prompt_history import PromptHistory
from app.models.prompt_lineage import PromptLineage
from app.models.prompt_rollback import PromptRollback
from app.models.decision import Decision
from app.models.token_saving import TokenSaving
from app.models.optimization_quality import OptimizationQuality
from app.services.ai_execution_service import execute_ai
# ---------- Request Model ----------

class TaskRequest(BaseModel):
    task: str


# ---------- Analysis ----------

class Analysis(BaseModel):
    category: str
    domain: str
    difficulty: str


# ---------- Token Information ----------

class Tokens(BaseModel):
    input: int
    estimated_output: int
    total: int


# ---------- AI Recommendation ----------

class Recommendation(BaseModel):
    best_ai: str
    alternatives: List[str]
    models: List[AIModel]


# ---------- Prompt Strategy ----------

class PromptStrategy(BaseModel):
    technique: str
    reason: str


# ---------- Final Response ----------

class TaskResponse(BaseModel):

    task: str

    analysis: Analysis

    complexity: Complexity

    tokens: Tokens

    recommendation: Recommendation

    model_router: ModelRouter

    provider: Provider

    prompt_strategy: PromptStrategy

    prompt_score: PromptScore

    cost_estimation: List[ModelCost]

    optimized_prompt: str

    prompt_templates: List[PromptTemplate]

    prompt_comparison: list[PromptCompare]

    execution_plan: ExecutionPlan
    
    ai_execution: AIExecutionResult

    benchmark: list[Benchmark]

    ai_capabilities: list[AICapability]

    recommendation_engine: RecommendationEngine

    response_validator: ResponseValidator

    quality_estimator: QualityEstimator

    prompt_evolution: PromptEvolution

    prompt_optimization: PromptOptimization

    prompt_version: PromptVersion

    prompt_history: PromptHistory

    prompt_lineage: PromptLineage

    prompt_rollback: PromptRollback

    decision: Decision

    token_saving: TokenSaving
    
    optimization_quality: OptimizationQuality
  