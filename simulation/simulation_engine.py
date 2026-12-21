from environment.warehouse import Warehouse
from environment.environment_manager import EnvironmentManager
from robotics.robot_controller import RobotController

class SimulationEngine:
    def __init__(self, width=10, height=10, initial_position=(0, 0),
                 initial_direction="NORTH", obstacles=None, objects=None):
        self.settings = {
            "width": width, "height": height, "initial_position": tuple(initial_position),
            "initial_direction": initial_direction,
            "obstacles": list(obstacles or []), "objects": [dict(o) for o in (objects or [])],
        }
        self._build()

    def _build(self):
        self.warehouse = Warehouse(
            self.settings["width"], self.settings["height"],
            self.settings["obstacles"], self.settings["objects"])
        self.environment = EnvironmentManager(self.warehouse)
        self.robot = RobotController(
            self.environment, self.settings["initial_position"], self.settings["initial_direction"])

    def start(self):
        return {"success": True, "message": "Simulation started.", **self.snapshot()}

    def execute(self, action):
        result = self.robot.execute_action(action)
        result["environment"] = self.warehouse.to_dict()
        return result

    def snapshot(self):
        return {"robot": self.robot.state.to_dict(), "environment": self.warehouse.to_dict()}

    def reset(self):
        self._build()
        return {"success": True, "message": "Simulation reset.", **self.snapshot()}
