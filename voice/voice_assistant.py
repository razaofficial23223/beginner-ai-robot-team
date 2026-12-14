
import streamlit as st
from gtts import gTTS
from io import BytesIO
from streamlit_mic_recorder import speech_to_text

from modules.conversation_brain import get_robot_response


def generate_voice(text, language):
    lang = "ur" if language == "Urdu" else "en"

    audio = BytesIO()
    speech = gTTS(text=text, lang=lang, slow=False)
    speech.write_to_fp(audio)

    return audio.getvalue()


def get_answer(question):

    q = question.lower().strip()

    responses = {
        "hi": "Hello Raza Ullah! How can I help you?",
        "hello": "Hello Raza Ullah! Welcome back!",
        "hey": "Hey! I am your Beginner AI Robot.",
        "how are you": "I am working perfectly. Thank you for asking!",
        "what is your name": "My name is Beginner AI Robot.",
        "who developed you": "I was developed by Raza Ullah.",
        "who is your developer": "My developer is Raza Ullah.",
        "thank you": "You are welcome! I am always ready to help.",
        "bye": "Goodbye! Have a wonderful day."
    }

    if q in responses:
        return responses[q]

    try:
        answer = get_robot_response(question)

        if answer:
            return answer

        return "Sorry, I could not understand your question."

    except Exception:
        return "Sorry, I am having a problem answering your question."


def show_voice():

    st.markdown("""
    <style>
    .robot-header {
        background: linear-gradient(135deg, #101c3a, #087ca7);
        padding: 25px;
        border-radius: 16px;
        text-align: center;
        color: white;
    }
    .robot-header h1 {
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="robot-header">
        <h1>🤖 AI Robot Conversation</h1>
        <p>Talk with your Beginner AI Robot</p>
        <p>Voice Input • Text Chat • Voice Replies</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    language = st.selectbox(
        "Choose Conversation Language",
        ["English", "Urdu"]
    )

    st.subheader("🎙️ Ask Your Robot by Voice")

    recognition_language = (
        "ur-PK" if language == "Urdu" else "en-US"
    )

    try:
        spoken_text = speech_to_text(
            language=recognition_language,
            start_prompt="🎙️ Start Speaking",
            stop_prompt="⏹️ Stop Recording",
            just_once=True,
            key="robot_speech_input"
        )
    except Exception as error:
        spoken_text = None
        st.warning("Microphone is not available: " + str(error))

    if "robot_last_voice" not in st.session_state:
        st.session_state.robot_last_voice = ""

    if "robot_chat_history" not in st.session_state:
        st.session_state.robot_chat_history = []

    if spoken_text and spoken_text != st.session_state.robot_last_voice:
        st.session_state.robot_last_voice = spoken_text
        st.session_state.robot_pending_question = spoken_text
        st.rerun()

    st.divider()

    st.subheader("💬 Text Conversation")

    for item in st.session_state.robot_chat_history:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

            if item.get("audio"):
                st.audio(item["audio"], format="audio/mp3")

    typed_question = st.chat_input(
        "Ask your robot anything..."
    )

    pending_question = st.session_state.pop(
        "robot_pending_question", None
    )

    question = typed_question or pending_question

    if question:

        st.session_state.robot_chat_history.append({
            "role": "user",
            "content": question
        })

        answer = get_answer(question)

        audio_data = None

        try:
            audio_data = generate_voice(answer, language)
        except Exception:
            st.warning(
                "Text answer is ready, but voice generation needs an internet connection."
            )

        st.session_state.robot_chat_history.append({
            "role": "assistant",
            "content": answer,
            "audio": audio_data
        })

        st.rerun()

    if st.button("🗑️ Clear Conversation"):
        st.session_state.robot_chat_history = []
        st.session_state.robot_last_voice = ""
        st.rerun()

    st.divider()

    st.caption(
        "Beginner AI Robot Team | Developed by Raza Ullah"
    )
