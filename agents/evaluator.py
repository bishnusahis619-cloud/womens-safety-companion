from typing import Dict, Any
from project.core.a2a_protocol import Message, Role

class Evaluator:
    def __init__(self):
        pass

    def evaluate(self, work_result: Dict[str, Any]) -> Dict[str, Any]:
        final = work_result["draft_text"] + "\nReminder: Non-emergency tool."
        return {"final_text": final}

    def to_message(self, result: Dict[str, Any]) -> Message:
        return Message(role=Role.EVALUATOR, content=result["final_text"], payload=result)
