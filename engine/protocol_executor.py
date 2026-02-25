from dataclasses import dataclass, field
from typing import List, Dict, Any


REQUIRED_FIELDS = [
    "protocol_version",
    "message_id",
    "agent",
    "decision",
    "action",
    "content",
    "consensus_signal"
]

VALID_ACTIONS = {"PROPOSE", "CRITIQUE", "SUPPORT", "REJECT", "REQUEST_REVISION"}
VALID_STAGES = {"PROPOSED", "REVIEW", "REVISION", "FINAL"}


def validate_message(msg: Dict[str, Any]) -> None:
    for field in REQUIRED_FIELDS:
        if field not in msg:
            raise ValueError(f"Missing field: {field}")

    if msg["action"]["type"] not in VALID_ACTIONS:
        raise ValueError("Invalid action type")

    if msg["decision"]["stage"] not in VALID_STAGES:
        raise ValueError("Invalid decision stage")


@dataclass
class DecisionState:
    decision_id: str
    version: int = 1
    stage: str = "PROPOSED"
    messages: List[Dict[str, Any]] = field(default_factory=list)
    blocking: bool = False
    requires_revision: bool = False
    supports: int = 0

    def apply_message(self, msg: Dict[str, Any]):
        self.messages.append(msg)

        signal = msg["consensus_signal"]

        if signal.get("blocking", False):
            self.blocking = True

        if signal.get("requires_revision", False):
            self.requires_revision = True

        if signal.get("supports_current_version", False):
            self.supports += 1

        if self.requires_revision:
            self.stage = "REVISION"
            self.version += 1
        elif not self.blocking and self.supports > 0:
            self.stage = "FINAL"
        else:
            self.stage = "REVIEW"


class ProtocolExecutor:
    def __init__(self):
        self.decisions: Dict[str, DecisionState] = {}

    def process_message(self, msg: Dict[str, Any]) -> DecisionState:
        validate_message(msg)

        decision_id = msg["decision"]["decision_id"]

        if decision_id not in self.decisions:
            self.decisions[decision_id] = DecisionState(decision_id)

        decision = self.decisions[decision_id]
        decision.apply_message(msg)

        return decision