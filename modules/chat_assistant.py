
import streamlit as st
import uuid

from modules.conversation_brain import (
    get_robot_response,
    save_conversation,
    get_conversation,
    clear_conversation
)


def show_chat():

    st.title("🤖 Beginner AI Robot")
    st.caption("Professional Knowledge-Based Assistant")

    if "robot_session_id" not in st.session_state:
        st.session_state.robot_session_id = uuid.uuid4().hex

    session_id = st.session_state.robot_session_id

    if "robot_messages" not in st.session_state:
        st.session_state.robot_messages = get_conversation(session_id)

    col1, col2 = st.columns([3, 1])

    with col1:
        st.success("Knowledge Database Connected")

    with col2:
        if st.button("🗑️ Clear Chat"):
            clear_conversation(session_id)
            st.session_state.robot_messages = []
            st.rerun()

    # Display chat history
    for message in st.session_state.robot_messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    question = st.chat_input("Ask your AI Robot...")

    if question:

        save_conversation(session_id, "user", question)

        st.session_state.robot_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Robot is thinking..."):

                answer = get_robot_response(question)

                st.markdown(answer)

        save_conversation(session_id, "assistant", answer)

        st.session_state.robot_messages.append({
            "role": "assistant",
            "content": answer
        })
