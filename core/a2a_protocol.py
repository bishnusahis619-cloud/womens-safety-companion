from dataclasses import dataclass
from enum import Enum
from typing import Dict, Any, Optional

class Role(str, Enum):
    USER="user"
    PLANNER="planner"
    WORKER="worker"
    EVALUATOR="evaluator"

@dataclass
class Message:
    role: Role
    content: str
    payload: Optional[Dict[str,Any]]=None

    def as_dict(self):
        return {"role": self.role, "content": self.content, "payload": self.payload}
