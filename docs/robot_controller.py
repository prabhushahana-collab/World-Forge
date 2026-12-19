class RobotController:

    def __init__(self):
        self.position = [0, 0]
        self.direction = "NORTH"
        self.action_history = []

    def execute_action(self, action):

        if action == "MOVE_FORWARD":
            if self.direction == "NORTH":
                self.position[1] += 1
            elif self.direction == "SOUTH":
                self.position[1] -= 1
            elif self.direction == "EAST":
                self.position[0] += 1
            elif self.direction == "WEST":
                self.position[0] -= 1

        elif action == "TURN_LEFT":
            directions = ["NORTH", "WEST", "SOUTH", "EAST"]
            self.direction = directions[
                (directions.index(self.direction) + 1) % 4
            ]

        elif action == "TURN_RIGHT":
            directions = ["NORTH", "EAST", "SOUTH", "WEST"]
            self.direction = directions[
                (directions.index(self.direction) + 1) % 4
            ]

        elif action == "PICK_OBJECT":
            self.action_history.append(action)
            return self.get_status()

        else:
            return {"error": "Invalid action"}

        self.action_history.append(action)
        return self.get_status()

    def get_status(self):
        return {
            "position": self.position,
            "direction": self.direction,
            "history": self.action_history
        }
