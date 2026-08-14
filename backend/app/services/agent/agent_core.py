from app.models.agent.agent_request import AgentRequest
from app.models.agent.agent_response import AgentResponse
from app.models.agent.agent_state import AgentState

from app.services.analyzer_service import analyze_task
from app.services.agent.agent_state_manager import start_agent
from app.services.agent.agent_state_service import save_agent_state

from app.services.decision_engine import make_decision


def run_agent(request: AgentRequest) -> AgentResponse:
    """
    AI Nexus Agent Core.

    Responsibilities:
    - accept an agent task
    - analyze the task
    - create the initial AgentState
    - generate the Agent decision
    - transition the Agent into running state
    - persist the complete Agent state
    - return structured analysis and state
    """

    # ---------------------------------------------------------
    # 1. Receive task
    # ---------------------------------------------------------
    task = request.task

    state = AgentState(
        task=task,
        status="analyzing",
    )

    # ---------------------------------------------------------
    # 2. Analyze task
    # ---------------------------------------------------------
    analysis = analyze_task(task)

    state.category = analysis.analysis.category
    state.domain = analysis.analysis.domain
    state.difficulty = analysis.analysis.difficulty

    # ---------------------------------------------------------
    # 3. Generate Agent decision
    # ---------------------------------------------------------
    decision = make_decision(
        state.category,
        state.difficulty,
    )

    state.recommended_model = decision.recommended_model
    state.decision_confidence = decision.confidence
    state.decision_reason = decision.reason
    state.estimated_cost = decision.estimated_cost
    state.estimated_speed = decision.estimated_speed

    # ---------------------------------------------------------
    # 4. Build execution plan information
    # ---------------------------------------------------------
    state.total_steps = len(
        analysis.execution_plan.steps
    )

    state.current_step = 0
    state.status = "planned"

    # ---------------------------------------------------------
    # 5. Start Agent
    # ---------------------------------------------------------
    state = start_agent(state)

    # ---------------------------------------------------------
    # 6. Persist complete Agent state
    #
    # IMPORTANT:
    # Persist AFTER decision information and running status
    # have been added.
    # ---------------------------------------------------------
    save_agent_state(state)

    # ---------------------------------------------------------
    # 7. Return API response
    # ---------------------------------------------------------
    return AgentResponse(
        state=state,
        analysis=analysis,
    )