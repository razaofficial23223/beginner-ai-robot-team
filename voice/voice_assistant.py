
import streamlit as st
from gtts import gTTS
from io import BytesIO


def show_voice():

    st.markdown("""
        <style>
        .voice-header {
            text-align: center;
            padding: 20px;
            border-radius: 15px;
            background: linear-gradient(135deg, #14213d, #0077b6);
            color: white;
            margin-bottom: 25px;
        }
        .voice-header h1 {
            color: white;
            font-size: 32px;
        }
        .voice-header p {
            color: #e0f2fe;
            font-size: 15px;
        }
        </style>
    """, unsafe_allow_html=True)

    st.markdown("""
        <div class="voice-header">
            <h1>🎙️ AI Robot Voice Studio</h1>
            <p>Professional Urdu & English Text-to-Speech</p>
        </div>
    """, unsafe_allow_html=True)

    st.subheader("📝 Enter Your Message")

    language = st.selectbox(
        "Choose Voice Language",
        ["Urdu", "English"]
    )

    message = st.text_area(
        "Your Text",
        height=160,
        placeholder="Write a message for your AI Robot..."
    )

    st.caption(f"Characters: {len(message)}")

    col1, col2 = st.columns(2)

    with col1:
        slow_voice = st.checkbox(
            "Slow Voice",
            value=False
        )

    with col2:
        st.info("MP3 Audio Output")

    if st.button(
        "🎵 Generate Robot Voice",
        use_container_width=True
    ):

        if not message.strip():
            st.warning("Please enter a message first.")

        else:
            try:
                lang_code = (
                    "ur" if language == "Urdu" else "en"
                )

                with st.spinner(
                    "🤖 Your robot is generating voice..."
                ):

                    audio_buffer = BytesIO()

                    speech = gTTS(
                        text=message.strip(),
                        lang=lang_code,
                        slow=slow_voice
                    )

                    speech.write_to_fp(audio_buffer)
                    audio_data = audio_buffer.getvalue()

                st.success(
                    "✅ Robot voice generated successfully!"
                )

                st.markdown("### 🔊 Audio Player")

                st.audio(
                    audio_data,
                    format="audio/mp3"
                )

                st.download_button(
                    label="⬇️ Download MP3 Voice",
                    data=audio_data,
                    file_name="beginner_ai_robot_voice.mp3",
                    mime="audio/mpeg",
                    use_container_width=True
                )

            except Exception as error:
                st.error(
                    "Voice generation failed. Please check your internet connection."
                )
                st.caption(f"Technical details: {error}")

    st.divider()

    st.markdown("""
        <div style="text-align:center; color:gray;">
            🤖 Beginner AI Robot Team<br>
            Voice Assistant Module
        </div>
    """, unsafe_allow_html=True)
