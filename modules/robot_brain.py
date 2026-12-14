
class RobotBrain:

    def __init__(self):
        self.robot_name = "Beginner AI Robot Team"

    def understand_command(self, command):

        command = command.lower().strip()

        commands = {
            "left_hand": [
                "بایاں ہاتھ اٹھاؤ",
                "اپنا بایاں ہاتھ اٹھاؤ",
                "raise your left hand"
            ],

            "right_hand": [
                "دایاں ہاتھ اٹھاؤ",
                "اپنا دایاں ہاتھ اٹھاؤ",
                "raise your right hand"
            ],

            "both_hands": [
                "دونوں ہاتھ اٹھاؤ",
                "raise both hands"
            ],

            "dance": [
                "ڈانس کرو",
                "ناچو",
                "dance"
            ],

            "greet": [
                "سلام کرو",
                "سلام کرو روبوٹ",
                "say hello"
            ],

            "stop": [
                "رک جاؤ",
                "بند ہو جاؤ",
                "stop"
            ]
        }

        for action, phrases in commands.items():
            if command in phrases:
                return action

        return "unknown"


# Test AI Brain
if __name__ == "__main__":

    robot = RobotBrain()

    tests = [
        "بایاں ہاتھ اٹھاؤ",
        "دایاں ہاتھ اٹھاؤ",
        "ڈانس کرو",
        "سلام کرو",
        "رک جاؤ"
    ]

    for command in tests:
        result = robot.understand_command(command)
        print(command, "==>", result)
