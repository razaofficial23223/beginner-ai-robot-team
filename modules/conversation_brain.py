
import sqlite3
import os
import re
from difflib import SequenceMatcher
from datetime import datetime

# =====================================
# PROFESSIONAL CONVERSATION BRAIN
# =====================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

os.makedirs(DATA_DIR, exist_ok=True)

DATABASE = os.path.join(DATA_DIR, "robot_knowledge.db")


# =====================================
# STARTER KNOWLEDGE DATABASE
# =====================================

STARTER_DATA = [

    # =================================
    # GREETINGS
    # =================================

    ("hello", "Hello! Welcome. How can I help you?", "greetings"),
    ("hi", "Hi! How are you today?", "greetings"),
    ("how are you", "I am working perfectly. Thank you! How are you?", "greetings"),
    ("what is your name", "I am Beginner AI Robot, your virtual assistant.", "greetings"),
    ("who are you", "I am Beginner AI Robot, created to help with learning and information.", "greetings"),
    ("good morning", "Good morning! Have a wonderful day.", "greetings"),
    ("good night", "Good night! Have a peaceful sleep.", "greetings"),
    ("thank you", "You are welcome! I am always ready to help.", "greetings"),
    ("goodbye", "Goodbye! Have a great day.", "greetings"),
    ("i am good", "That's great! What would you like to talk about?", "greetings"),
    ("i am fine", "Glad to hear that! How can I help you?", "greetings"),
    ("nice", "Thank you! It's nice talking with you.", "greetings"),
    ("your name", "My name is Beginner AI Robot.", "greetings"),
    ("i am good and you", "I am working perfectly. Thank you!", "greetings"),
    ("can you help me", "Of course! Tell me what you need help with.", "greetings"),
    ("how is your developer", "My developer created me to help people learn.", "about"),

    # =================================
    # ROMAN URDU
    # =================================

    ("salam", "Wa Alaikum Assalam! Aap kaise hain?", "greetings"),
    ("assalam o alaikum", "Wa Alaikum Assalam! Khush aamdeed.", "greetings"),
    ("tum kasa ho", "Main theek hoon! Aap sunayein, kaise hain?", "greetings"),
    ("aap ka naam kya hai", "Mera naam Beginner AI Robot hai.", "greetings"),
    ("shukriya", "Aap ka khair maqdam hai!", "greetings"),
    ("main theek hun", "Yeh sun kar acha laga! Aaj kya seekhna chahenge?", "greetings"),

    # =================================
    # URDU
    # =================================

    ("السلام علیکم", "وعلیکم السلام! آپ کیسے ہیں؟", "greetings"),
    ("آپ کیسے ہیں", "میں ٹھیک ہوں، شکریہ! آپ سنائیں؟", "greetings"),
    ("آپ کا نام کیا ہے", "میرا نام Beginner AI Robot ہے۔", "greetings"),
    ("آپ کون ہیں", "میں Beginner AI Robot ہوں، آپ کا ورچوئل اسسٹنٹ۔", "greetings"),
    ("شکریہ", "آپ کا خیرمقدم ہے! میں مدد کے لیے حاضر ہوں۔", "greetings"),

    # =================================
    # PROFESSIONAL ROBOT INTRODUCTION
    # =================================

    ("introduce yourself", """Hello! Welcome to Beginner AI Robot.

My name is Beginner AI Robot. I am an educational virtual assistant developed by Raza Ullah.

ABOUT MY DEVELOPER:

I was developed by Raza Ullah, a Computer Science student interested in programming, artificial intelligence, software development, and modern technology.

MY MAIN PURPOSE:

My main purpose is to help students, beginners, and technology learners understand different subjects. I aim to make learning easier through simple explanations and educational information.

MY MAIN FEATURES:

1. General Knowledge: I can answer questions available in my knowledge database.

2. Computer Education: I can explain computer hardware, software, operating systems, RAM, CPU, and databases.

3. Programming: I can introduce Python, HTML, CSS, JavaScript, variables, functions, loops, and basic programming concepts.

4. Science: I can explain basic scientific topics such as gravity, energy, electricity, water, and the solar system.

5. Education: I can provide information about learning methods, study habits, and educational subjects.

6. Urdu Communication: My knowledge database includes Urdu questions and answers.

7. English Communication: I can respond to supported English questions.

8. Voice Assistant: My project includes a voice feature that can convert supported text into speech.

9. Conversation History: My chat system can save messages for a conversation session.

10. Knowledge Database: I use SQLite to store questions, answers, and conversation history.

11. Smart Question Matching: I use text similarity to recognize some differently written questions.

12. User-Friendly Interface: My website uses Streamlit to provide an interactive interface.

MY TECHNOLOGY:

My project is developed mainly with Python. Streamlit is used for the website interface, SQLite is used for database storage, and additional Python libraries support different features.

MY KNOWLEDGE SYSTEM:

When a user asks a question, my program searches the knowledge database for a matching question. If a suitable answer is found, I display the saved answer. If the answer is not available, I inform the user.

MY LIMITATIONS:

I am a beginner-level, rule-based educational virtual assistant. I am not a fully trained generative AI model. I do not automatically know everything, and my answers depend on the information stored in my database.

MY FUTURE GOALS:

My project can be improved with more educational information, better language matching, additional voice features, improved conversation management, and new learning tools.

MY MESSAGE:

Technology is an important part of modern life. Learning programming requires patience, curiosity, creativity, and regular practice. Every successful project starts with a small idea.

Thank you for visiting Beginner AI Robot.

I am Beginner AI Robot, developed by Raza Ullah. Let's learn something new today!""", "about"),

    ("tell me about yourself", "I am Beginner AI Robot, an educational virtual assistant developed by Raza Ullah. I help with supported questions about education, computers, programming, science, and technology.", "about"),

    ("who developed you", "I was developed by Raza Ullah as an educational Python and Streamlit project.", "about"),

    ("who is your developer", "My developer is Raza Ullah, a Computer Science student interested in programming and technology.", "about"),

    ("what is your purpose", "My purpose is to help students learn about computers, programming, science, education, and technology.", "about"),

    ("what can you do", "I can answer supported questions from my knowledge database and provide educational information.", "about"),

    ("what are your features", "My features include a knowledge database, smart question matching, conversation history, a Streamlit interface, and a Voice Assistant.", "about"),

    ("are you real ai", "I am a rule-based educational virtual assistant. I use a knowledge database and text matching rather than a fully trained generative AI model.", "about"),

    # =================================
    # COMPUTER
    # =================================

    ("what is computer", "A computer is an electronic device that processes data.", "computer"),
    ("what is python", "Python is a popular programming language known for its simple syntax.", "computer"),
    ("what is programming", "Programming means writing instructions that tell a computer what to do.", "computer"),
    ("what is html", "HTML is used to create the structure of web pages.", "computer"),
    ("what is css", "CSS is used to style and design web pages.", "computer"),
    ("what is javascript", "JavaScript is a programming language used to make websites interactive.", "computer"),
    ("what is database", "A database stores and organizes information so it can be accessed easily.", "computer"),
    ("what is artificial intelligence", "Artificial Intelligence helps computers perform tasks that usually require human intelligence.", "computer"),
    ("what is streamlit", "Streamlit is a Python framework for building interactive web applications.", "computer"),
    ("what is variable", "A variable is a named storage location for a value in a program.", "computer"),
    ("what is function", "A function is a reusable block of code that performs a particular task.", "computer"),
    ("what is loop", "A loop repeats a block of code while a condition or sequence allows it.", "computer"),
    ("what is operating system", "An operating system manages computer hardware and software.", "computer"),
    ("what is ram", "RAM is temporary memory used by a computer while programs are running.", "computer"),
    ("what is cpu", "The CPU processes instructions and performs calculations in a computer.", "computer"),
    ("what is internet", "The internet is a worldwide network connecting computers and devices.", "computer"),

    # =================================
    # SCIENCE
    # =================================

    ("what is science", "Science is the systematic study of the natural world through observation and experiments.", "science"),
    ("what is gravity", "Gravity is the force of attraction between objects with mass.", "science"),
    ("what is water", "Water is a chemical compound made of hydrogen and oxygen: H2O.", "science"),
    ("what is solar system", "The solar system consists of the Sun and the objects that orbit it.", "science"),
    ("what is energy", "Energy is the ability to do work or cause change.", "science"),
    ("what is electricity", "Electricity is associated with the presence and movement of electric charges.", "science"),

    # =================================
    # EDUCATION
    # =================================

    ("what is education", "Education is the process of gaining knowledge, skills and understanding.", "education"),
    ("how to learn programming", "Start with basic concepts, practise small programs, and gradually build projects.", "education"),
    ("how to improve english", "Read simple English, learn new words, listen carefully and practise speaking every day.", "education"),
    ("how to study", "Make a simple timetable, study one topic at a time and revise regularly.", "education"),

]


# =====================================
# DATABASE CONNECTION
# =====================================

def get_connection():
    return sqlite3.connect(DATABASE)


# =====================================
# CREATE DATABASE
# =====================================

def initialize_database():

    with get_connection() as conn:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS knowledge (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                category TEXT DEFAULT 'general',
                created_at TEXT NOT NULL,
                UNIQUE(question)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversation_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                session_id TEXT NOT NULL,
                role TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        for question, answer, category in STARTER_DATA:

            conn.execute("""
                INSERT OR IGNORE INTO knowledge
                (question, answer, category, created_at)
                VALUES (?, ?, ?, ?)
            """, (
                question,
                answer,
                category,
                datetime.now().isoformat()
            ))


# =====================================
# TEXT NORMALIZATION
# =====================================

def normalize_text(text):

    text = str(text).lower().strip()

    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    replacements = {
        "kesa": "kaise",
        "kese": "kaise",
        "kaisa": "kaise",
        "hun": "hoon",
        "hu": "hoon",
        "hn": "hoon",
        "ap": "aap",
        "tm": "tum"
    }

    words = text.split()

    words = [
        replacements.get(word, word)
        for word in words
    ]

    return " ".join(words)


# =====================================
# ADD NEW KNOWLEDGE
# =====================================

def add_knowledge(question, answer, category="general"):

    question = question.strip()
    answer = answer.strip()

    if not question or not answer:
        return False

    try:

        with get_connection() as conn:

            conn.execute("""
                INSERT INTO knowledge
                (question, answer, category, created_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(question)
                DO UPDATE SET
                    answer = excluded.answer,
                    category = excluded.category
            """, (
                question,
                answer,
                category,
                datetime.now().isoformat()
            ))

        return True

    except sqlite3.Error:
        return False


# =====================================
# SMART QUESTION MATCHING
# =====================================

def search_knowledge(question, minimum_score=0.62):

    query = normalize_text(question)

    if not query:
        return None

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT question, answer, category
            FROM knowledge
        """).fetchall()

    best_answer = None
    best_score = 0

    query_words = set(query.split())

    for saved_question, answer, category in rows:

        saved = normalize_text(saved_question)
        saved_words = set(saved.split())

        if query == saved:

            return {
                "answer": answer,
                "category": category,
                "score": 1.0
            }

        similarity = SequenceMatcher(
            None, query, saved
        ).ratio()

        overlap = 0

        for query_word in query_words:

            for saved_word in saved_words:

                word_similarity = SequenceMatcher(
                    None, query_word, saved_word
                ).ratio()

                if word_similarity >= 0.82:
                    overlap += 1
                    break

        if query_words and saved_words:

            word_score = overlap / max(
                len(query_words),
                len(saved_words)
            )

        else:
            word_score = 0

        score = (
            similarity * 0.60
            + word_score * 0.40
        )

        if score > best_score:

            best_score = score

            best_answer = {
                "answer": answer,
                "category": category,
                "score": score
            }

    if best_score >= minimum_score:
        return best_answer

    return None


# =====================================
# CONVERSATION HISTORY
# =====================================

def save_conversation(session_id, role, message):

    with get_connection() as conn:

        conn.execute("""
            INSERT INTO conversation_history
            (session_id, role, message, created_at)
            VALUES (?, ?, ?, ?)
        """, (
            session_id,
            role,
            message,
            datetime.now().isoformat()
        ))


def get_conversation(session_id, limit=20):

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT role, message
            FROM conversation_history
            WHERE session_id = ?
            ORDER BY id DESC
            LIMIT ?
        """, (session_id, limit)).fetchall()

    rows.reverse()

    return [
        {"role": role, "content": message}
        for role, message in rows
    ]


def clear_conversation(session_id):

    with get_connection() as conn:

        conn.execute("""
            DELETE FROM conversation_history
            WHERE session_id = ?
        """, (session_id,))


# =====================================
# ROBOT RESPONSE
# =====================================

def get_robot_response(question):

    initialize_database()

    result = search_knowledge(question)

    if result:
        return result["answer"]

    return (
        "مجھے اس سوال کا جواب اپنے Knowledge Database میں نہیں ملا۔ "
        "آپ سوال کو دوسرے انداز میں لکھ سکتے ہیں یا اس کا جواب "
        "Knowledge Database میں شامل کر سکتے ہیں۔"
    )


# =====================================
# DATABASE STATISTICS
# =====================================

def get_knowledge_count():

    initialize_database()

    with get_connection() as conn:

        result = conn.execute("""
            SELECT COUNT(*) FROM knowledge
        """).fetchone()

    return result[0]


# =====================================
# INITIALIZE DATABASE
# =====================================

initialize_database()
