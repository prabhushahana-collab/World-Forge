class ActionHandler:
    def __init__(self, robot_controller):
        self.robot = robot_controller

    def handle(self, action):
        return self.robot.execute_action(action)
