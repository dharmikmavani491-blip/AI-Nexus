from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    Float,
    JSON,
)

from app.database.database import Base


class PromptMemory(Base):

    __tablename__ = "prompt_memory"

    id = Column(Integer, primary_key=True, index=True)

    # ------------------------------------------------------------
    # Prompt Information
    # ------------------------------------------------------------

    original_prompt = Column(Text)
    optimized_prompt = Column(Text)

    category = Column(String)
    model_used = Column(String)
    response = Column(Text, nullable=True)

    provider = Column(String, nullable=True)

    # ------------------------------------------------------------
    # Token Optimization Metrics
    # ------------------------------------------------------------

    tokens_before = Column(Integer)
    tokens_after = Column(Integer)

    # ------------------------------------------------------------
    # AI Execution Token Metrics
    # ------------------------------------------------------------

    input_tokens = Column(Integer, nullable=True)
    output_tokens = Column(Integer, nullable=True)
    total_tokens = Column(Integer, nullable=True)

    # ------------------------------------------------------------
    # AI Execution Metrics
    # ------------------------------------------------------------

    execution_status = Column(String, nullable=True)
    execution_cost = Column(Float, nullable=True)
    execution_time_ms = Column(Float, nullable=True)

    # ------------------------------------------------------------
    # Quality
    # ------------------------------------------------------------

    quality_score = Column(Integer)

    # ------------------------------------------------------------
    # Memory / Learning
    # ------------------------------------------------------------

    embedding = Column(JSON, nullable=True)

    usage_count = Column(Integer, default=0)

    last_used = Column(DateTime, nullable=True)

    user_rating = Column(Float, default=0.0)

    success_score = Column(Float, default=0.0)


class AgentStateRecord(Base):

    __tablename__ = "agent_state"

    id = Column(Integer, primary_key=True, index=True)

    task = Column(Text, nullable=False)

    status = Column(String, nullable=False, default="initialized")

    category = Column(String, nullable=True)
    domain = Column(String, nullable=True)
    difficulty = Column(String, nullable=True)

    current_step = Column(Integer, nullable=False, default=0)
    previous_action = Column(String, nullable=True)
    total_steps = Column(Integer, nullable=False, default=0)
    next_action = Column(String, nullable=True)
    step_result = Column(Text, nullable=True) 
    
    recommended_model = Column(String, nullable=True)
    decision_confidence = Column(Integer, nullable=True)
    decision_reason = Column(Text, nullable=True)
    estimated_cost = Column(String, nullable=True)
    estimated_speed = Column(String, nullable=True)  


class AgentExecutionResultRecord(Base):
    """
    Persist the structured result of one Agent execution step.
    """

    __tablename__ = "agent_execution_result"

    id = Column(Integer, primary_key=True, index=True)

    agent_state_id = Column(Integer, nullable=False, index=True)

    step_number = Column(Integer, nullable=False)

    attempt_number = Column(Integer, nullable=False, default=1)

    status = Column(String, nullable=False)

    result = Column(Text, nullable=True)

    error = Column(Text, nullable=True)

    execution_time_ms = Column(Float, nullable=True)

    completed_at = Column(String, nullable=True)