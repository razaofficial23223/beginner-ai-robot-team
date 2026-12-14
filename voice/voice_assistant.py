
import streamlit as st
from io import BytesIO
from gtts import gTTS

try:
    from streamlit_mic_recorder import speech_to_text
    MIC_AVAILABLE = True
except ImportError:
    MIC_AVAILABLE = False

from modules.conversation_brain import get_robot_response


# ==========================================
# PAGE CONFIGURATION
# ==========================================

def setup_voice_session():

    if "voice_messages" not in st.session_state:
        st.session_state.voice_messages = []

    if "last_voice_text" not in st.session_state:
        st.session_state.last_voice_text = ""

    if "voice_pending_question" not in st.session_state:
        st.session_state.voice_pending_question = None


# ==========================================
# TEXT TO SPEECH
# ==========================================

def generate_voice(text, language="English"):

    language_code = "ur" if language == "Urdu" else "en"

    audio_buffer = BytesIO()

    speech = gTTS(
        text=text,
        lang=language_code,
        slow=False
    )

    speech.write_to_fp(audio_buffer)

    audio_buffer.seek(0)

    return audio_buffer.getvalue()


# ==========================================
# ROBOT RESPONSE
# ==========================================

def get_answer(question):

    question = str(question).strip()

    if not question:
        return "Please ask me a question."

    greetings = {
        "hi": "Hello! Welcome to Beginner AI Robot. How can I help you?",
        "hello": "Hello! I am your AI Robot. What would you like to learn?",
        "hey": "Hey! I am ready to help you.",
        "how are you": "I am working perfectly. Thank you for asking!",
        "what is your name": "My name is Beginner AI Robot.",
        "who are you": "I am Beginner AI Robot, developed by Raza Ullah.",
        "who developed you": "I was developed by Raza Ullah.",
        "thank you": "You are welcome! I am always ready to help.",
        "bye": "Goodbye! Have a wonderful day."
    }

    normalized = question.lower().strip().rstrip("?!.")

    if normalized in greetings:
        return greetings[normalized]

    try:
        answer = get_robot_response(question)

        if answer:
            return answer

        return "Sorry, I could not find an answer."

    except Exception as error:
        return "Sorry, I could not process your question."


# ==========================================
# PROCESS QUESTION
# ==========================================

def process_question(question, language):

    if not question:
        return

    st.session_state.voice_messages.append({
        "role": "user",
        "content": question
    })

    answer = get_answer(question)

    audio_data = None

    try:
        audio_data = generate_voice(answer, language)
    except Exception:
        st.warning(
            "Voice generation is unavailable. "
            "Please check your internet connection."
        )

    st.session_state.voice_messages.append({
        "role": "assistant",
        "content": answer,
        "audio": audio_data
    })


# ==========================================
# MAIN VOICE ASSISTANT
# ==========================================

def show_voice():

    setup_voice_session()

    st.markdown("""
    <style>
    .voice-header {
        background: linear-gradient(135deg, #101c3a, #087ca7);
        padding: 30px;
        border-radius: 18px;
        text-align: center;
        color: white;
    }

    .voice-header h1 {
        color: white;
        font-size: 30px;
    }

    .voice-header p {
        color: #e8f5ff;
        font-size: 16px;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="voice-header">
        <h1>🤖 AI Robot Voice Studio</h1>
        <p>Speak with your Beginner AI Robot</p>
        <p>🎙️ Voice Input | 💬 Text Chat | 🔊 Voice Reply</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    language = st.selectbox(
        "🌐 Select Conversation Language",
        ["English", "Urdu"]
    )

    recognition_language = (
        "ur-PK" if language == "Urdu" else "en-US"
    )

    st.divider()

    # ======================================
    # MICROPHONE INPUT
    # ======================================

    st.subheader("🎙️ Talk With Your Robot")

    if MIC_AVAILABLE:

        try:
            spoken_text = speech_to_text(
                language=recognition_language,
                start_prompt="🎙️ Start Speaking",
                stop_prompt="⏹️ Stop Recording",
                just_once=True,
                key="professional_robot_microphone"
            )

            if spoken_text:
                if spoken_text != st.session_state.last_voice_text:

                    st.session_state.last_voice_text = spoken_text
                    st.session_state.voice_pending_question = spoken_text

        except Exception:
            st.warning(
                "Microphone is unavailable. "
                "Please allow microphone permission in your browser."
            )

    else:
        st.warning(
            "Microphone package is missing. "
            "Please install streamlit-mic-recorder."
        )

    # ======================================
    # CHAT HISTORY
    # ======================================

    st.divider()
    st.subheader("💬 Robot Conversation")

    for message in st.session_state.voice_messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("audio"):
                st.audio(
                    message["audio"],
                    format="audio/mp3"
                )

    # ======================================
    # TEXT INPUT
    # ======================================

    typed_question = st.chat_input(
        "Type your question to the robot..."
    )

    pending_question = st.session_state.voice_pending_question

    if pending_question:
        st.session_state.voice_pending_question = None

    question = typed_question or pending_question

    if question:

        with st.spinner("🤖 Robot is thinking..."):

            process_question(question, language)

        st.rerun()

    # ======================================
    # CLEAR CONVERSATION
    # ======================================

    st.divider()

    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):

        st.session_state.voice_messages = []
        st.session_state.last_voice_text = ""
        st.session_state.voice_pending_question = None

        st.rerun()

    st.caption(
        "Beginner AI Robot Team | Developed by Raza Ullah"
    )
