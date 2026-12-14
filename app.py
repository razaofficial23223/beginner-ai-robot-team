
import streamlit as st
import sys

sys.path.insert(0, ".")

from robot.robot_design import show_robot
from robot.robot_controls import show_controls
from modules.chat_assistant import show_chat
from modules.robot_status import show_status
from voice.voice_assistant import show_voice

st.set_page_config(
    page_title="Beginner AI Robot Team",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Beginner AI Robot Team")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "Robot Control", "AI Chat",
     "Voice Assistant", "Robot Status"]
)

if page == "Home":
    st.subheader("Welcome to Our AI Robot Website")
    show_robot()

elif page == "Robot Control":
    show_controls()

elif page == "AI Chat":
    show_chat()

elif page == "Voice Assistant":
    show_voice()

elif page == "Robot Status":
    show_status()

st.caption("Developed by Raza Ullah")
