import asyncio
from backend.display_agent import display_agent

async def run_action_agent(context: dict):
    attempts = 0
    action = context.get("action", "unknown")
    params = context.get("params", {})

    while attempts < 3:
        attempts += 1
        try:
            msg = f"Attempt {attempts}: Performing {action} with {params}"
            display_agent.log_progress(msg)
            await asyncio.sleep(1)

            if params.get("force_fail") and attempts < 3:
                raise Exception("Simulated failure")

            result = {"status": "success", "action": action, "params": params}
            display_agent.log_progress(f"Action '{action}' succeeded.")
            display_agent.summarize()
            return result

        except Exception as e:
            display_agent.log_progress(f"Action failed on attempt {attempts}: {e}")
            if attempts == 3:
                failure_msg = {"status": "failed", "action": action, "error": str(e)}
                display_agent.log_progress("Action failed after 3 attempts.")
                display_agent.summarize()
                return failure_msg
