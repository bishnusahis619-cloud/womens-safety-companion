from typing import Dict, Any, List
from project.tools.tools import time_of_day_risk_lookup, travel_mode_recommendation, packing_checklist_generator, safety_tip_search
from project.core.a2a_protocol import Message, Role

class Worker:
    def __init__(self):
        pass

    def work(self, plan: Dict[str, Any], session_state: Dict[str, Any]) -> Dict[str, Any]:
        trip = plan["trip_profile"]
        time_of_day = trip["time_of_day"]
        mode = trip["mode"]

        route = time_of_day_risk_lookup(time_of_day)
        mode_advice = travel_mode_recommendation(mode, time_of_day)
        checklist = packing_checklist_generator("city_commute", time_of_day)
        tips = safety_tip_search(plan["raw_user_input"])

        text = f"Safety Plan:\n{route}\n{mode_advice}\nChecklist:\n" + "\n".join(f"- {c}" for c in checklist) + "\nTips:\n" + "\n".join(f"- {t}" for t in tips)

        return {"draft_text": text}

    def to_message(self, result: Dict[str, Any]) -> Message:
        return Message(role=Role.WORKER, content=result["draft_text"], payload=result)
