from dataclasses import dataclass, field

@dataclass
class RobotState:
    x: int = 0
    y: int = 0
    direction: str = "NORTH"
    carrying: str | None = None
    stopped: bool = False
    action_history: list = field(default_factory=list)

    def to_dict(self):
        return {
            "position": {"x": self.x, "y": self.y},
            "direction": self.direction,
            "carrying": self.carrying,
            "stopped": self.stopped,
            "action_history": list(self.action_history),
        }
