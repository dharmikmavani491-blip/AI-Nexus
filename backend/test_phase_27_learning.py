from app.models.agent.agent_history_context import AgentHistoryContext
from app.services.agent.agent_outcome_service import evaluate_execution_outcome

history = AgentHistoryContext(
    agent_state_id=1,
    total_results=3,
    completed_steps=3,
    failed_steps=0,
    failure_count=0,
    consecutive_failures=0,
    has_failure_pattern=False,
    previous_status="success",
    previous_result="Step completed successfully",
)

outcome = evaluate_execution_outcome(history)

assert outcome == "success"

print("PASS: Phase 27 learning-informed outcome validation")
