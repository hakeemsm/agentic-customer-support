from backend.action_agent import run_action_agent
from backend.display_agent import display_agent

async def handle_customer_request(request: dict):
    confirmation = request.get("confirmation", "").lower()
    if confirmation not in ["yes", "y", "confirm"]:
        display_agent.log_progress("Caller declined action. Ending call politely.")
        return {"status": "cancelled", "reason": "caller declined"}

    action_context = {
        "action": request.get("action"),
        "params": request.get("params", {})
    }
    return await run_action_agent(action_context)
