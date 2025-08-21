from backend.bus import publish_event

class DisplayAgent:
    def __init__(self):
        self.actions_log = []

    def log_progress(self, message: str):
        self.actions_log.append(message)
        publish_event("display", {"progress": message})

    def summarize(self):
        summary = {
            "status": "complete",
            "summary": self.actions_log
        }
        publish_event("display", summary)
        return summary

display_agent = DisplayAgent()
