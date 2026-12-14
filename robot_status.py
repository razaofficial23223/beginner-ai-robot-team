
import streamlit as st

def show_status():
    st.header("🤖 Robot System Status")

    col1, col2 = st.columns(2)

    with col1:
        st.success("AI Brain: Online")
        st.success("Virtual Robot: Ready")

    with col2:
        st.success("Urdu Voice: Ready")
        st.success("Chat Assistant: Ready")

    st.info("Beginner AI Robot Team is running!")
