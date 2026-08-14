from app.models.agent.agent_state import AgentState
from app.services.agent.agent_execution_service import get_agent_history_context


state = AgentState(
    task="12.10.4 unsaved agent test"
)

try:
    get_agent_history_context(state)
    print("FAIL: unsaved Agent was accepted")
except ValueError as e:
    print("PASS: unsaved Agent blocked")
    print(e)