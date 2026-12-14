
import streamlit as st
import sqlite3
import ast
import operator
import uuid
import os
import re
from datetime import datetime

DB_PATH = "data/robot_chat.db"

os.makedirs("data", exist_ok=True)

# Safe mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):
    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value

            if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Power limit exceeded")

                result = OPERATORS[type(node.op)](left, right)

                if abs(result) > 1e100:
                    raise ValueError("Number too large")

                return result

            if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
                return OPERATORS[type(node.op)](evaluate(node.operand))

            raise ValueError("Invalid calculation")

        return evaluate(tree)

    except Exception:
        return None


def setup_database():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)


def save_message(session_id, role, content):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """INSERT INTO messages
            (session_id, role, content, created_at)
            VALUES (?, ?, ?, ?)""",
            (session_id, role, content, datetime.now().isoformat())
        )


def load_messages(session_id):
    with sqlite3.connect(DB_PATH) as conn:
        rows = conn.execute(
            """SELECT role, content FROM messages
            WHERE session_id = ? ORDER BY id""",
            (session_id,)
        ).fetchall()

    return [{"role": role, "content": content} for role, content in rows]


def clear_messages(session_id):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            "DELETE FROM messages WHERE session_id = ?",
            (session_id,)
        )


def robot_brain(question):
    q = question.lower().strip()

    # Greetings
    if any(word in q for word in [
        "hello", "hi", "salam", "assalam", "اسلام"
    ]):
        return "وعلیکم السلام! میں آپ کا AI Robot Assistant ہوں۔ آپ کیا سیکھنا چاہتے ہیں؟"

    # Time and date
    if "time" in q or "وقت" in q:
        return "موجودہ وقت: " + datetime.now().strftime("%I:%M %p")

    if "date" in q or "تاریخ" in q:
        return "آج کی تاریخ: " + datetime.now().strftime("%d-%m-%Y")

    # Mathematics
    expression = re.sub(
        r"^(calculate|solve|what is|answer)\s+",
        "",
        q
    )

    expression = expression.replace("×", "*").replace("÷", "/")

    if re.fullmatch(r"[\d\s+\-*/().%]+", expression):
        result = calculate(expression)

        if result is not None:
            return f"Calculation Result: {result}"

    # Computer knowledge
    computer_topics = {
        "python": "Python ایک آسان اور مشہور programming language ہے۔",
        "html": "HTML ویب پیج کا بنیادی ڈھانچہ بنانے کے لیے استعمال ہوتی ہے۔",
        "css": "CSS ویب سائٹ کے design اور styling کے لیے استعمال ہوتی ہے۔",
        "streamlit": "Streamlit Python کی مدد سے ویب ایپس بنانے کی لائبریری ہے۔",
        "database": "Database معلومات کو منظم طریقے سے محفوظ کرتا ہے۔",
        "computer": "Computer ایک electronic machine ہے جو data process کرتا ہے۔",
        "programming": "Programming کا مطلب کمپیوٹر کو ہدایات دینا ہے۔",
        "python loop": "Python میں for اور while loops بار بار کام کرنے کے لیے استعمال ہوتے ہیں۔",
        "variable": "Variable ایک نام ہے جس میں کوئی value محفوظ کی جاتی ہے۔",
        "function": "Function کوڈ کا ایسا حصہ ہے جسے دوبارہ استعمال کیا جا سکتا ہے۔",
        "artificial intelligence": "Artificial Intelligence ایسی ٹیکنالوجی ہے جس سے کمپیوٹر ذہین کام کر سکتے ہیں۔"
    }

    for topic, answer in computer_topics.items():
        if topic in q:
            return answer

    # Basic educational questions
    if "who are you" in q or "تم کون" in q:
        return "میں Beginner AI Robot Team کا virtual assistant ہوں۔"

    if "your name" in q or "نام کیا" in q:
        return "میرا نام Beginner AI Robot ہے۔"

    if "help" in q or "مدد" in q:
        return (
            "میں ان کاموں میں مدد کر سکتا ہوں:\n"
            "- Basic Mathematics\n"
            "- Computer Science\n"
            "- Python Programming\n"
            "- General Knowledge\n"
            "- Basic Urdu and English conversation"
        )

    # Unknown questions
    return (
        "مجھے اس سوال کا جواب ابھی معلوم نہیں۔ "
        "آپ سوال کو تھوڑا آسان یا واضح انداز میں لکھیں۔ "
        "میں اپنے موجودہ علم کے مطابق مدد کرنے کی کوشش کروں گا۔"
    )


def show_chat():
    setup_database()

    st.title("🤖 Beginner AI Robot")
    st.caption("Smart Rule-Based Assistant | No API Required")

    if "robot_session_id" not in st.session_state:
        st.session_state.robot_session_id = uuid.uuid4().hex

    session_id = st.session_state.robot_session_id

    if "robot_messages" not in st.session_state:
        st.session_state.robot_messages = load_messages(session_id)

    col1, col2 = st.columns([3, 1])

    with col1:
        style = st.selectbox(
            "Answer Style",
            ["Detailed", "Short", "Easy Explanation"]
        )

    with col2:
        if st.button("Clear Chat"):
            clear_messages(session_id)
            st.session_state.robot_messages = []
            st.rerun()

    for msg in st.session_state.robot_messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("Ask your robot anything...")

    if question:
        save_message(session_id, "user", question)

        st.session_state.robot_messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Robot is thinking..."):
                answer = robot_brain(question)

                if style == "Short":
                    answer = answer.split("\n")[0]

                st.markdown(answer)

        save_message(session_id, "assistant", answer)

        st.session_state.robot_messages.append({
            "role": "assistant",
            "content": answer
        })
