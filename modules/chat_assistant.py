
import streamlit as st
from openai import OpenAI

MODEL = "gpt-6.2-sol"

SYSTEM_PROMPT = """
You are Beginner AI Robot Team, an intelligent and friendly AI assistant.

Your job is to help users like a high-quality AI tutor.

LANGUAGE:
- Understand Urdu, Roman Urdu and English.
- Reply in the same language the user uses.
- If the user writes Roman Urdu, reply in simple Roman Urdu.
- If the user writes Urdu, reply in Urdu script.
- If the user writes English, reply in English.

ANSWER QUALITY:
- Understand the complete question before answering.
- Give relevant, accurate and useful answers.
- Do not repeat your introduction unnecessarily.
- Do not give fixed replies to different questions.
- Explain difficult topics in simple words.
- Use examples when helpful.
- For educational questions, teach step by step.
- For coding questions, provide working code and explain it.
- For maths, show the calculation steps.
- For unclear questions, ask a short clarification.
- Understand follow-up questions using chat history.
- Be polite, patient and friendly.
- Never invent facts. Admit when you are unsure.
- Keep answers concise or detailed according to the user's request.

You can help with:
General knowledge, education, mathematics, science,
computer science, programming, technology, translations,
writing, explanations and everyday questions.

For instructions, explain what to do step by step.
"""

def get_client():
    try:
        key = st.secrets["OPENAI_API_KEY"]
        return OpenAI(api_key=key)
    except Exception:
        st.error("API Key is missing. Check Streamlit Secrets.")
        return None


def get_reply(client, messages, style):
    instructions = SYSTEM_PROMPT + "\nAnswer style: " + style

    response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=messages[-16:]
    )

    return response.output_text


def show_chat():
    st.title("🤖 Beginner AI Robot")
    st.caption("Your Smart AI Assistant")

    if "robot_messages" not in st.session_state:
        st.session_state.robot_messages = []

    col1, col2 = st.columns([3, 1])

    with col1:
        style = st.selectbox(
            "Answer Style",
            ["Detailed", "Short", "Easy Explanation"]
        )

    with col2:
        if st.button("Clear Chat"):
            st.session_state.robot_messages = []
            st.rerun()

    for msg in st.session_state.robot_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask me anything...")

    if question:
        st.session_state.robot_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        client = get_client()

        if client:
            with st.chat_message("assistant"):
                with st.spinner("Robot is thinking..."):
                    try:
                        answer = get_reply(
                            client,
                            st.session_state.robot_messages,
                            style
                        )

                        if not answer:
                            answer = "Sorry, I could not generate an answer."

                        st.markdown(answer)

                        st.session_state.robot_messages.append({
                            "role": "assistant",
                            "content": answer
                        })

                    except Exception as error:
                        st.error("AI Error: " + str(error))
