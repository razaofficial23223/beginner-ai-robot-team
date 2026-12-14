
import streamlit as st

def show_chat():
    st.header("💬 AI Robot Chat Assistant")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    message = st.chat_input("اپنا سوال لکھیں...")

    if message:
        if "سلام" in message or "السلام علیکم" in message:
            reply = "وعلیکم السلام! میں آپ کا روبوٹ ہوں۔"
        elif "نام" in message:
            reply = "میرا نام Beginner AI Robot ہے۔"
        elif "کیسے ہو" in message:
            reply = "میں بالکل تیار ہوں!"
        else:
            reply = "معاف کیجیے، میں ابھی یہ بات نہیں سمجھ سکا۔"

        st.session_state.chat_history.append(
            {"user": message, "robot": reply}
        )

    for chat in st.session_state.chat_history:
        st.write("👤 آپ:", chat["user"])
        st.success("🤖 روبوٹ: " + chat["robot"])
