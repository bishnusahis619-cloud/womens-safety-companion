from typing import Dict, Any, List
from project.core.a2a_protocol import Message, Role

class Planner:
    def __init__(self):
        pass

    def _infer_time_of_day(self, text: str) -> str:
        lowered = text.lower()
        if any(t in lowered for t in ["night","late","11 pm","11pm","12 am","12am","1 am","1am"]):
            return "late_night"
        if any(t in lowered for t in ["evening","8 pm","9 pm","10 pm"]):
            return "evening"
        if any(t in lowered for t in ["afternoon","3 pm","4 pm","5 pm"]):
            return "afternoon"
        if any(t in lowered for t in ["morning","7 am","8 am","9 am"]):
            return "morning"
        return "unspecified"

    def _infer_mode(self, text: str) -> str:
        lowered = text.lower()
        if any(w in lowered for w in ["cab","uber","ola","taxi"]):
            return "cab"
        if "bus" in lowered:
            return "bus"
        if any(w in lowered for w in ["train","metro"]):
            return "train"
        if any(w in lowered for w in ["auto","rikshaw","rickshaw"]):
            return "auto_rickshaw"
        if any(w in lowered for w in ["walk","walking","on foot"]):
            return "walk"
        return "unspecified"

    def _infer_companions(self, text: str) -> str:
        lowered = text.lower()
        if any(w in lowered for w in ["alone","solo","by myself"]):
            return "alone"
        if any(w in lowered for w in ["friend","friends","group"]):
            return "with_friends"
        if any(w in lowered for w in ["family","parents","sister","brother"]):
            return "with_family"
        return "unspecified"

    def plan(self, user_input: str, session_state: Dict[str, Any]) -> Dict[str, Any]:
        time_of_day = self._infer_time_of_day(user_input)
        mode = self._infer_mode(user_input)
        companions = self._infer_companions(user_input)
        return {
            "raw_user_input": user_input,
            "trip_profile": {
                "time_of_day": time_of_day,
                "mode": mode,
                "companions": companions,
            },
            "memory_hints": {
                "common_routes": session_state.get("common_routes", []),
                "typical_travel_times": session_state.get("typical_travel_times", []),
            },
            "worker_tasks": [
                "Summarise the travel scenario.",
                "Call time-of-day risk lookup.",
                "Suggest safer mode considerations.",
                "Generate checklist.",
                "Generate trusted-contact reminders.",
            ],
        }

    def to_message(self, plan: Dict[str, Any]) -> Message:
        return Message(role=Role.PLANNER, content="plan", payload=plan)
