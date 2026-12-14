
import os
import re
import sqlite3
from difflib import SequenceMatcher
from datetime import datetime


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

DATABASE = os.path.join(DATA_DIR, "robot_brain_professional.db")


# ==========================================
# PROFESSIONAL KNOWLEDGE DATABASE
# ==========================================

STARTER_DATA = [

    # GREETINGS
    ("hi", "Hello! Welcome back. How can I help you today?", "greetings"),
    ("hello", "Hello! It is nice to talk with you.", "greetings"),
    ("hey", "Hey! I am your Beginner AI Robot.", "greetings"),
    ("good morning", "Good morning! I hope you have a wonderful day.", "greetings"),
    ("good afternoon", "Good afternoon! How can I help you?", "greetings"),
    ("good evening", "Good evening! Welcome to my AI Robot.", "greetings"),
    ("assalamualaikum", "Wa Alaikum Assalam! How can I help you?", "greetings"),
    ("salam", "Wa Alaikum Assalam! Welcome!", "greetings"),
    ("what is up", "Everything is running smoothly. What about you?", "greetings"),
    ("nice to meet you", "Nice to meet you too!", "greetings"),

    # DAILY CONVERSATION
    ("how are you", "I am doing great! Thank you for asking. How are you?", "conversation"),
    ("how are you today", "I am working perfectly today. How are you?", "conversation"),
    ("are you fine", "Yes! I am working properly. Thank you for asking.", "conversation"),
    ("are you okay", "Yes, everything is working fine. How can I help?", "conversation"),
    ("i am fine", "That is wonderful! What would you like to talk about?", "conversation"),
    ("i am good", "Great! I am happy to hear that. How can I help you?", "conversation"),
    ("i am fine and you", "I am fine too! Thank you for asking.", "conversation"),
    ("i am good and you", "I am doing great too! What are you learning today?", "conversation"),
    ("what are you doing", "I am here to answer your questions and help you learn.", "conversation"),
    ("what is your work", "My job is to answer questions and help people learn.", "conversation"),
    ("can you help me", "Of course! Ask me your question and I will try to help.", "conversation"),
    ("thank you", "You are welcome! I am always ready to help.", "conversation"),
    ("thanks", "You are welcome! Keep learning and exploring.", "conversation"),
    ("sorry", "No problem! How can I help you?", "conversation"),
    ("goodbye", "Goodbye! Have a wonderful day. See you again!", "conversation"),
    ("bye", "Goodbye! Take care and keep learning.", "conversation"),
    ("good night", "Good night! Have a peaceful night.", "conversation"),
    ("nice", "Thank you! What would you like to discuss?", "conversation"),

    # ROBOT INTRODUCTION
    ("introduce yourself", "Hello! I am Beginner AI Robot, a virtual assistant developed by Raza Ullah. I can help with education, computers, programming, science, mathematics and general knowledge. I am designed to make learning easier through simple explanations. I use a knowledge database to answer questions. I can communicate through text and, when enabled, voice features. I am an educational project and I am continuously being improved. How can I help you today?", "about"),
    ("tell me about yourself", "I am Beginner AI Robot. I am an educational virtual assistant developed by Raza Ullah. My purpose is to help people learn about technology, education, science and computers.", "about"),
    ("what is your name", "My name is Beginner AI Robot. You can call me Robot!", "about"),
    ("who are you", "I am Beginner AI Robot, your educational virtual assistant.", "about"),
    ("who developed you", "I was developed by Raza Ullah as a Beginner AI Robot project.", "about"),
    ("who is your developer", "My developer is Raza Ullah.", "about"),
    ("who is your creator", "I was created by Raza Ullah.", "about"),
    ("what is your purpose", "My purpose is to help people learn, understand technology and find educational information.", "about"),
    ("are you a real robot", "I am a virtual software robot. I run on a computer and do not have a physical body.", "about"),
    ("are you human", "No, I am a virtual AI assistant, not a human.", "about"),
    ("are you real ai", "I am a rule-based educational assistant that uses a knowledge database. I am not a full generative AI model.", "about"),
    ("how old are you", "I do not have a human age. I am a software project.", "about"),
    ("where do you live", "I live inside this software application, not in a physical house.", "about"),
    ("what can you do", "I can answer questions from my knowledge database, explain educational topics and support basic conversations.", "about"),
    ("do you speak urdu", "Yes! I can respond to supported Urdu and English questions.", "about"),

    # COMPUTER
    ("what is computer", "A computer is an electronic machine that accepts data, processes it, stores it and produces information.", "computer"),
    ("what is cpu", "CPU stands for Central Processing Unit. It is commonly called the brain of a computer.", "computer"),
    ("what is ram", "RAM stands for Random Access Memory. It temporarily stores data while programs are running.", "computer"),
    ("what is rom", "ROM stands for Read Only Memory. It stores information that is generally retained without power.", "computer"),
    ("what is keyboard", "A keyboard is an input device used to enter text, numbers and commands.", "computer"),
    ("what is mouse", "A mouse is a pointing device used to control the cursor on a computer screen.", "computer"),
    ("what is monitor", "A monitor is an output device that displays text, images and videos.", "computer"),
    ("what is software", "Software is a set of programs and instructions that tell a computer what to do.", "computer"),
    ("what is hardware", "Hardware means the physical parts of a computer, such as the keyboard, monitor and CPU.", "computer"),
    ("what is operating system", "An operating system manages computer hardware and software. Examples include Windows, Linux and Android.", "computer"),
    ("what is internet", "The internet is a worldwide network that connects computers and devices to share information.", "computer"),
    ("what is website", "A website is a collection of related web pages available through the internet.", "computer"),
    ("what is python", "Python is a popular programming language known for its readable and beginner-friendly syntax.", "computer"),
    ("what is c plus plus", "C++ is a general-purpose programming language used in software, games and performance-focused applications.", "computer"),
    ("what is programming", "Programming is the process of writing instructions that tell a computer how to perform tasks.", "computer"),
    ("what is database", "A database is an organized collection of information that can be stored, searched and updated.", "computer"),
    ("what is artificial intelligence", "Artificial Intelligence, or AI, is a field of computing that develops systems capable of tasks such as recognizing patterns, understanding language and making predictions.", "computer"),
    ("what is machine learning", "Machine Learning is a branch of AI in which computers learn patterns from data to make predictions or decisions.", "computer"),

    # SCIENCE
    ("what is science", "Science is the systematic study of the natural world through observation and experiments.", "science"),
    ("what is physics", "Physics is the branch of science that studies matter, energy, motion and forces.", "science"),
    ("what is chemistry", "Chemistry is the branch of science that studies substances, their properties and how they change.", "science"),
    ("what is biology", "Biology is the scientific study of living organisms.", "science"),
    ("what is gravity", "Gravity is a force of attraction between objects that have mass.", "science"),
    ("what is energy", "Energy is the ability to cause change or do work.", "science"),
    ("what is electricity", "Electricity is associated with electric charges and their movement.", "science"),
    ("what is solar system", "The solar system consists of the Sun and the objects that orbit it, including planets, moons and smaller bodies.", "science"),
    ("how many planets", "There are eight recognized planets in our solar system.", "science"),
    ("what is water", "Water is a chemical substance with the formula H2O. Each molecule contains two hydrogen atoms and one oxygen atom.", "science"),

    # MATHEMATICS
    ("what is mathematics", "Mathematics is the study of numbers, quantities, shapes, patterns and relationships.", "math"),
    ("what is addition", "Addition is a mathematical operation used to combine numbers.", "math"),
    ("what is subtraction", "Subtraction is a mathematical operation used to find the difference between numbers.", "math"),
    ("what is multiplication", "Multiplication is a mathematical operation that represents repeated addition.", "math"),
    ("what is division", "Division is a mathematical operation used to split a quantity into equal parts.", "math"),
    ("what is percentage", "A percentage is a way of expressing a number as a fraction of 100.", "math"),
    ("what is algebra", "Algebra is a branch of mathematics that uses letters and symbols to represent numbers and relationships.", "math"),

    # EDUCATION
    ("what is education", "Education is the process of gaining knowledge, skills, values and understanding.", "education"),
    ("why is education important", "Education helps people develop knowledge, solve problems and make informed decisions.", "education"),
    ("how to study", "Make a simple study plan, focus on one topic at a time, practise questions and revise regularly.", "education"),
    ("how to improve english", "Read simple English every day, learn new words, practise speaking and write short sentences.", "education"),
    ("how to learn programming", "Start with basic concepts, practise small programs, understand errors and build simple projects.", "education"),

    # URDU AND ROMAN URDU
    ("آپ کیسے ہیں", "میں بالکل ٹھیک ہوں، آپ کیسے ہیں؟", "urdu"),
    ("کیا حال ہے", "الحمدللہ، سب اچھا ہے۔ آپ سنائیں؟", "urdu"),
    ("آپ کا نام کیا ہے", "میرا نام Beginner AI Robot ہے۔", "urdu"),
    ("آپ کو کس نے بنایا", "مجھے رضا اللہ نے تیار کیا ہے۔", "urdu"),
    ("آپ کون ہیں", "میں Beginner AI Robot ہوں، ایک ورچوئل تعلیمی اسسٹنٹ۔", "urdu"),
    ("سلام", "وعلیکم السلام! آپ کیسے ہیں؟", "urdu"),
    ("شکریہ", "آپ کا خیرمقدم ہے! میں آپ کی مدد کے لیے حاضر ہوں۔", "urdu"),
    ("کیا آپ ٹھیک ہیں", "جی ہاں، میں ٹھیک کام کر رہا ہوں۔ آپ کیسے ہیں؟", "urdu"),
    ("آپ کیا کر سکتے ہیں", "میں تعلیم، کمپیوٹر، سائنس، ریاضی اور عمومی معلومات کے سوالات میں مدد کر سکتا ہوں۔", "urdu"),
    ("aap kaise hain", "Main bilkul theek hoon! Aap kaise hain?", "urdu"),
    ("ap ka nam kya hai", "Mera naam Beginner AI Robot hai.", "urdu"),
    ("tum kon ho", "Main Beginner AI Robot hoon, aap ka virtual assistant.", "urdu"),
    ("tumhein kis ne banaya", "Mujhe Raza Ullah ne develop kiya hai.", "urdu"),
    ("kya hal hai", "Alhamdulillah, sab acha hai. Aap sunayein?", "urdu"),
    ("shukriya", "Aap ka welcome hai! Main madad ke liye hazir hoon.", "urdu"),
]


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS knowledge (
                question TEXT PRIMARY KEY,
                answer TEXT NOT NULL,
                category TEXT DEFAULT 'general'
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.executemany("""
            INSERT OR IGNORE INTO knowledge
            (question, answer, category)
            VALUES (?, ?, ?)
        """, STARTER_DATA)

        connection.commit()


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize_text(text):

    text = str(text).lower().strip()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    replacements = {
        "whats": "what is",
        "whos": "who is",
        "ur": "your",
        "u": "you",
        "r": "are",
        "plz": "please",
        "pls": "please",
        "ap": "aap",
        "mein": "main",
        "ho": "hain"
    }

    words = text.split()
    words = [replacements.get(word, word) for word in words]

    return " ".join(words)


# ==========================================
# ADD NEW KNOWLEDGE
# ==========================================

def add_knowledge(question, answer, category="general"):

    question = normalize_text(question)

    if not question or not answer:
        return False

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO knowledge (question, answer, category)
            VALUES (?, ?, ?)
            ON CONFLICT(question)
            DO UPDATE SET
                answer = excluded.answer,
                category = excluded.category
        """, (question, answer, category))

        connection.commit()

    return True


# ==========================================
# SEARCH KNOWLEDGE
# ==========================================

def search_knowledge(question):

    normalized = normalize_text(question)

    if not normalized:
        return None

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT question, answer, category
            FROM knowledge
        """).fetchall()

    best_answer = None
    best_score = 0

    input_words = set(normalized.split())

    for row in rows:

        saved_question = normalize_text(row["question"])

        if normalized == saved_question:
            return row["answer"]

        similarity = SequenceMatcher(
            None,
            normalized,
            saved_question
        ).ratio()

        saved_words = set(saved_question.split())

        if input_words and saved_words:
            overlap = len(input_words & saved_words) / max(
                len(input_words),
                len(saved_words)
            )
            score = max(similarity, overlap)
        else:
            score = similarity

        if score > best_score:
            best_score = score
            best_answer = row["answer"]

    if best_score >= 0.78:
        return best_answer

    return None


# ==========================================
# CONVERSATION HISTORY
# ==========================================

def save_conversation(session_id, role, content):

    with get_connection() as connection:

        connection.execute("""
            INSERT INTO conversation_history
            (session_id, role, content)
            VALUES (?, ?, ?)
        """, (session_id, role, content))

        connection.commit()


def get_conversation(session_id):

    with get_connection() as connection:

        rows = connection.execute("""
            SELECT role, content
            FROM conversation_history
            WHERE session_id = ?
            ORDER BY id
        """, (session_id,)).fetchall()

    return [
        {"role": row["role"], "content": row["content"]}
        for row in rows
    ]


def clear_conversation(session_id):

    with get_connection() as connection:

        connection.execute("""
            DELETE FROM conversation_history
            WHERE session_id = ?
        """, (session_id,))

        connection.commit()


# ==========================================
# MAIN ROBOT RESPONSE ENGINE
# ==========================================

def get_robot_response(question):

    question = str(question).strip()

    if not question:
        return "Please ask me a question."

    answer = search_knowledge(question)

    if answer:
        return answer

    return (
        "I am sorry, I do not have a reliable answer to this question "
        "in my current knowledge database. "
        "Please try asking in another way or ask me about education, "
        "computers, programming, science or mathematics."
    )


# ==========================================
# DATABASE INFORMATION
# ==========================================

def get_knowledge_count():

    with get_connection() as connection:

        result = connection.execute("""
            SELECT COUNT(*) AS total
            FROM knowledge
        """).fetchone()

    return result["total"]


# ==========================================
# START ROBOT BRAIN
# ==========================================

initialize_database()

def show_voice():
    import streamlit as st

    st.header("🤖 AI Robot Voice Assistant")

    question = st.text_input("اپنا سوال لکھیں:")

    if st.button("Send"):
        if question:
            answer = get_robot_response(question)
            st.write("Robot:", answer)

