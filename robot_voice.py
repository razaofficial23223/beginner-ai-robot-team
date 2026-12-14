
import pyttsx3

class RobotVoice:

    def __init__(self):
        self.engine = pyttsx3.init()

    def speak(self, text):
        print("ROBOT:", text)
        self.engine.say(text)
        self.engine.runAndWait()
