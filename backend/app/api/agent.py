from fastapi import APIRouter

from app.models.agent.agent_request import AgentRequest
from app.models.agent.agent_response import AgentResponse
from app.services.agent.agent_core import run_agent


router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"],
)


@router.post(
    "/",
    response_model=AgentResponse,
)
def run(request: AgentRequest):
    return run_agent(request)