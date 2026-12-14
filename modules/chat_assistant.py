
import streamlit as st

def get_robot_reply(message):
    message = message.lower().strip()

    if any(word in message for word in ["hi", "hello", "hey", "salam", "السلام علیکم", "سلام"]):
        return "Hello! Assalam-o-Alaikum! I am your AI Robot. How can I help you?"

    elif any(word in message for word in ["how are you", "how r u", "کیسے ہو"]):
        return "I am fine! Thank you. How are you?"

    elif any(word in message for word in ["your name", "who are you", "نام کیا", "تم کون"]):
        return "My name is Beginner AI Robot Team!"

    elif any(word in message for word in ["what can you do", "your features", "کیا کر سکتے"]):
        return "I can chat, understand simple commands, control a virtual robot and speak Urdu!"

    elif any(word in message for word in ["help", "مدد"]):
        return "Sure! You can ask me about my name, features, robot controls or voice assistant."

    elif any(word in message for word in ["thank", "thanks", "شکریہ"]):
        return "You are welcome! I am always ready to help."

    elif any(word in message for word in ["bye", "goodbye", "الوداع"]):
        return "Goodbye! See you again!"

    elif "robot" in message:
        return "I am your Beginner AI Robot. Tell me what you want me to do!"

    else:
        return "I am still learning. Please ask me in simple English or Urdu."


def show_chat():
    st.header("💬 AI Robot Chat Assistant")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    message = st.chat_input("Write your message...")

    if message:
        reply = get_robot_reply(message)

        st.session_state.chat_history.append({
            "user": message,
            "robot": reply
        })

    for chat in st.session_state.chat_history:
        st.write("👤 You:", chat["user"])
        st.success("🤖 Robot: " + chat["robot"])

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()
