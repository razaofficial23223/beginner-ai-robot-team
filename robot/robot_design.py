
import streamlit as st

def show_robot():
    st.markdown("""
    <div style="text-align:center; padding:25px;">
        <div style="font-size:100px;">🤖</div>
        <h2 style="color:#00d4ff;">BEGINNER AI ROBOT</h2>
        <p>Robot Status: Ready</p>
        <p>AI Brain: Active</p>
        <p>Voice System: Active</p>
    </div>
    """, unsafe_allow_html=True)
