
class VirtualRobot:

    def __init__(self):
        self.action = "ready"

    def move(self, command):
        self.action = command
        print("ROBOT ACTION:", self.action)

    def stop(self):
        self.action = "stop"
        print("ROBOT STOPPED!")
