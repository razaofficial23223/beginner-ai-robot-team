
import streamlit as st
import subprocess

def show_voice():
    st.header("🔊 Urdu Robot Voice Assistant")

    message = st.text_input(
        "Write a message for the robot:",
        "السلام علیکم، میں آپ کا روبوٹ ہوں۔"
    )

    if st.button("Speak"):
        output = "/tmp/robot_voice.wav"

        result = subprocess.run(
            ["espeak-ng", "-v", "ur", "-w", output, message],
            capture_output=True,
            text=True
        )

        if result.returncode == 0:
            with open(output, "rb") as audio:
                st.audio(audio.read(), format="audio/wav")
            st.success("Voice generated successfully!")
        else:
            st.error("Voice generation failed.")
