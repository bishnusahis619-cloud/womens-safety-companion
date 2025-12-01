from typing import List

def time_of_day_risk_lookup(time_of_day: str) -> str:
    return f"Time-based notes for {time_of_day}"

def travel_mode_recommendation(mode: str, time_of_day: str) -> str:
    return f"Advice for {mode} during {time_of_day}"

def packing_checklist_generator(trip_type: str, time_of_day: str) -> List[str]:
    return ["Phone charged", "Emergency contact", "ID"]

def safety_tip_search(query: str) -> List[str]:
    return ["Share trip with trusted contact", "Stay aware"]

def summarize_text(text: str, max_chars: int = 300) -> str:
    return text[:max_chars]
