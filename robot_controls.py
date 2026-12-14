
import streamlit as st
from modules.robot_brain import RobotBrain
from robot.virtual_robot import VirtualRobot
from robot.robot_visual import show_robot_animation

def show_controls():
    st.header("🤖 Robot Control Center")

    if "robot_brain" not in st.session_state:
        st.session_state.robot_brain = RobotBrain()

    if "virtual_robot" not in st.session_state:
        st.session_state.virtual_robot = VirtualRobot()

    if "robot_action" not in st.session_state:
        st.session_state.robot_action = "ready"

    commands = {
        "Left Hand": "بایاں ہاتھ اٹھاؤ",
        "Right Hand": "دایاں ہاتھ اٹھاؤ",
        "Both Hands": "دونوں ہاتھ اٹھاؤ",
        "Dance": "ڈانس کرو",
        "Greet": "سلام کرو",
        "Stop": "رک جاؤ"
    }

    col1, col2 = st.columns(2)

    for index, (label, command) in enumerate(commands.items()):
        with (col1 if index % 2 == 0 else col2):
            if st.button(label, use_container_width=True):
                action = st.session_state.robot_brain.understand_command(command)
                robot = st.session_state.virtual_robot

                if action == "stop":
                    robot.stop()
                elif action != "unknown":
                    robot.move(action)

                st.session_state.robot_action = action

    action = st.session_state.robot_action
    st.success("Robot Action: " + action)

    st.subheader("Virtual Robot Animation")
    show_robot_animation(action)
