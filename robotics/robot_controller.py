from .robot_state import RobotState
from .movement_engine import MovementEngine

class RobotController:
    VALID_ACTIONS = {"MOVE_FORWARD", "TURN_LEFT", "TURN_RIGHT", "PICK_OBJECT", "DROP_OBJECT", "STOP"}

    def __init__(self, environment_manager, initial_position=(0, 0), direction="NORTH"):
        self.environment = environment_manager
        x, y = initial_position
        if not self.environment.warehouse.in_bounds(x, y) or self.environment.warehouse.is_blocked(x, y):
            raise ValueError("Initial robot position is invalid or blocked.")
        self.state = RobotState(x=x, y=y, direction=direction)
        self.movement = MovementEngine()

    def execute_action(self, action):
        if not isinstance(action, str):
            return {"success": False, "error": "Action must be a string."}
        action = action.strip().upper()
        if action not in self.VALID_ACTIONS:
            return {"success": False, "error": f"Unsupported action: {action}"}
        if self.state.stopped and action != "STOP":
            return {"success": False, "error": "Robot is stopped. Reset the simulation to continue."}

        message = "Action executed successfully."
        if action == "MOVE_FORWARD":
            nx, ny = self.movement.next_position(self.state.x, self.state.y, self.state.direction)
            allowed, error = self.environment.can_enter(nx, ny)
            if not allowed:
                return {"success": False, "error": error, "state": self.state.to_dict()}
            self.state.x, self.state.y = nx, ny
        elif action == "TURN_LEFT":
            self.state.direction = self.movement.turn_left(self.state.direction)
        elif action == "TURN_RIGHT":
            self.state.direction = self.movement.turn_right(self.state.direction)
        elif action == "PICK_OBJECT":
            if self.state.carrying:
                return {"success": False, "error": "Robot is already carrying an object.", "state": self.state.to_dict()}
            obj = self.environment.pick_object(self.state.x, self.state.y)
            if obj is None:
                return {"success": False, "error": "No object available at the robot's current position.", "state": self.state.to_dict()}
            self.state.carrying = obj["id"]
            message = f"Picked up {obj['id']}."
        elif action == "DROP_OBJECT":
            if not self.state.carrying:
                return {"success": False, "error": "Robot is not carrying an object.", "state": self.state.to_dict()}
            # Restore the carried object data kept by the controller.
            obj = self._carried_object
            if not self.environment.drop_object(obj, self.state.x, self.state.y):
                return {"success": False, "error": "Cannot drop object at the current position.", "state": self.state.to_dict()}
            self.state.carrying = None
            self._carried_object = None
        elif action == "STOP":
            self.state.stopped = True

        if action == "PICK_OBJECT":
            self._carried_object = obj
        self.state.action_history.append(action)
        return {"success": True, "message": message, "state": self.state.to_dict()}

    def reset_state(self, position=(0, 0), direction="NORTH"):
        self.state = RobotState(x=position[0], y=position[1], direction=direction)
        self._carried_object = None
