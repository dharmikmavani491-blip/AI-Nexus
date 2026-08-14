from app.services.agent.agent_state_service import (
    save_agent_state,
    get_agent_state,
    update_agent_state,
)

from app.services.agent.agent_execution_service import (
    execute_current_step,
)

from app.models.agent.agent_state import AgentState
from app.models.agent.agent_execution_step import AgentExecutionStep


steps = [
    AgentExecutionStep(
        step_number=1,
        title="Understand",
        description="Analyze the task",
    ),
    AgentExecutionStep(
        step_number=2,
        title="Design",
        description="Plan the solution",
    ),
    AgentExecutionStep(
        step_number=3,
        title="Implement",
        description="Write the code",
    ),
    AgentExecutionStep(
        step_number=4,
        title="Test",
        description="Test the solution",
    ),
    AgentExecutionStep(
        step_number=5,
        title="Review",
        description="Review the result",
    ),
]


# ---------------------------------------------------------
# 1. CREATE
# ---------------------------------------------------------

state = AgentState(
    task="12.7 end-to-end persistence test",
    status="running",
    category="Programming",
    domain="Software Development",
    difficulty="Easy",
    total_steps=5,
    recommended_model="Gemini",
    decision_confidence=94,
    decision_reason="Fast and inexpensive",
    estimated_cost="Low",
    estimated_speed="Very Fast",
)

state = execute_current_step(state, steps)

record = save_agent_state(state)

print("CREATE")
print("ID:", record.id)
print("STEP:", state.current_step)
print("STATUS:", state.status)


# ---------------------------------------------------------
# 2. RELOAD
# ---------------------------------------------------------

state = get_agent_state(record.id)

print("RELOAD")
print("STEP:", state.current_step)
print("STATUS:", state.status)
print("PREVIOUS:", state.previous_action)
print("NEXT:", state.next_action)


# ---------------------------------------------------------
# 3. RESUME + PERSIST
# ---------------------------------------------------------

state = execute_current_step(state, steps)

state = update_agent_state(
    record.id,
    state,
)

print("RESUME")
print("STEP:", state.current_step)
print("STATUS:", state.status)
print("PREVIOUS:", state.previous_action)
print("NEXT:", state.next_action)


# ---------------------------------------------------------
# 4. COMPLETE REMAINING STEPS
# ---------------------------------------------------------

while state.status != "completed":

    state = execute_current_step(
        state,
        steps,
    )

    state = update_agent_state(
        record.id,
        state,
    )

print("COMPLETE")
print("STEP:", state.current_step)
print("STATUS:", state.status)
print("PREVIOUS:", state.previous_action)
print("NEXT:", state.next_action)


# ---------------------------------------------------------
# 5. FINAL RELOAD
# ---------------------------------------------------------

final_state = get_agent_state(record.id)

print("FINAL RELOAD")
print("STEP:", final_state.current_step)
print("TOTAL:", final_state.total_steps)
print("STATUS:", final_state.status)
print("PREVIOUS:", final_state.previous_action)
print("NEXT:", final_state.next_action)
print("RESULT:", final_state.step_result)


# ---------------------------------------------------------
# 6. VERIFY DECISION DATA SURVIVED
# ---------------------------------------------------------

print("DECISION")
print("MODEL:", final_state.recommended_model)
print("CONFIDENCE:", final_state.decision_confidence)
print("REASON:", final_state.decision_reason)
print("COST:", final_state.estimated_cost)
print("SPEED:", final_state.estimated_speed)