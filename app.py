
import streamlit as st

# ---------------------------------
# EDUAI - VERSION 1 (NO API)
# ---------------------------------

st.set_page_config(
    page_title="EduAI - Study Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 EduAI")
st.subheader("Learn. Practice. Improve.")
st.write("Your personal study companion.")

# Subjects and sample learning content
study_content = {
    "Mathematics": {
        "Real Numbers": "Real numbers include rational and irrational numbers. The Fundamental Theorem of Arithmetic states that every composite number can be expressed as a product of primes uniquely, apart from the order of the factors.",
        "Polynomials": "A polynomial is an algebraic expression containing variables with non-negative integer powers. The zeroes of a polynomial are the values of the variable for which the polynomial becomes zero.",
        "Quadratic Equations": "A quadratic equation has the standard form ax² + bx + c = 0, where a is not zero. Its roots can be found using the quadratic formula."
    },
    "Science": {
        "Life Processes": "Life processes are essential activities performed by living organisms to maintain life. They include nutrition, respiration, transportation and excretion.",
        "Control and Coordination": "The nervous system and hormones coordinate activities in the human body. Neurons transmit messages called nerve impulses.",
        "Electricity": "Electric current is the rate of flow of electric charge. Ohm's law states that V = IR, where V is potential difference, I is current and R is resistance."
    },
    "English": {
        "Reading Skills": "Read a passage carefully, identify its central idea, and use evidence from the passage to answer questions.",
        "Writing Skills": "Good writing should be clear, organised and appropriate to its purpose and audience.",
        "Grammar": "Grammar helps us arrange words correctly to communicate meaning clearly."
    },
    "Social Science": {
        "Nationalism in Europe": "Nationalism is a feeling of collective identity and belonging among people who share a common history, culture or political aspirations.",
        "Resources and Development": "Resources are materials available in the environment that can be used to satisfy human needs.",
        "Power Sharing": "Power sharing distributes power among different organs, levels and groups in a democracy."
    },
    "Computer Science": {
        "Introduction to Python": "Python is a high-level programming language. It is commonly used for automation, data analysis and application development."
    }
}

# Sample quizzes
quiz_data = {
    "Mathematics": [
        {
            "question": "What is the degree of 5x² + 3x + 7?",
            "options": ["1", "2", "3", "0"],
            "answer": "2"
        },
        {
            "question": "Which number is irrational?",
            "options": ["2", "4", "√2", "9"],
            "answer": "√2"
        }
    ],
    "Science": [
        {
            "question": "Which gas is used in aerobic respiration?",
            "options": ["Nitrogen", "Oxygen", "Hydrogen", "Helium"],
            "answer": "Oxygen"
        },
        {
            "question": "What is the SI unit of electric current?",
            "options": ["Volt", "Ohm", "Ampere", "Watt"],
            "answer": "Ampere"
        }
    ],
    "English": [
        {
            "question": "Which is a noun?",
            "options": ["Quickly", "Beautiful", "Honesty", "Run"],
            "answer": "Honesty"
        }
    ],
    "Social Science": [
        {
            "question": "What does democracy mean?",
            "options": [
                "Rule by one person",
                "Rule by the people",
                "Rule by the army",
                "Rule by a king"
            ],
            "answer": "Rule by the people"
        }
    ],
    "Computer Science": [
        {
            "question": "Which function displays output in Python?",
            "options": ["input()", "print()", "show()", "write()"],
            "answer": "print()"
        }
    ]
}

# Sidebar
st.sidebar.title("📚 EduAI Menu")

grade = st.sidebar.selectbox(
    "Select your class",
    ["Class 6", "Class 7", "Class 8", "Class 9",
     "Class 10", "Class 11", "Class 12", "Other"]
)

subject = st.sidebar.selectbox(
    "Choose a subject",
    list(study_content.keys())
)

page = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Smart Notes", "Practice Quiz", "Progress Tracker"]
)

# Session data
if "completed_topics" not in st.session_state:
    st.session_state.completed_topics = []

if "quiz_results" not in st.session_state:
    st.session_state.quiz_results = []

# Dashboard
if page == "Dashboard":
    st.header("🏠 Study Dashboard")
    st.write(f"Welcome to EduAI! You are studying **{grade}**.")

    st.subheader("Your learning areas")

    for name in study_content:
        st.write(f"📖 {name}: {len(study_content[name])} sample topics")

    st.info(
        "Choose Smart Notes to study or Practice Quiz "
        "to test your understanding."
    )

# Smart Notes
elif page == "Smart Notes":
    st.header("📖 Smart Notes")
    st.write(f"Subject: **{subject}**")

    topic = st.selectbox(
        "Choose a topic",
        list(study_content[subject].keys())
    )

    st.subheader(topic)
    st.write(study_content[subject][topic])

    if st.button("Mark topic as completed"):
        if topic not in st.session_state.completed_topics:
            st.session_state.completed_topics.append(topic)
            st.success("Topic marked as completed!")

    if topic in st.session_state.completed_topics:
        st.success("You have completed this topic.")

# Practice Quiz
elif page == "Practice Quiz":
    st.header("📝 Practice Quiz")
    questions = quiz_data[subject]

    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}

    for i, q in enumerate(questions):
        st.write(f"**Question {i + 1}: {q['question']}**")

        st.session_state.quiz_answers[i] = st.radio(
            "Choose your answer:",
            q["options"],
            key=f"{subject}_question_{i}"
        )

    if st.button("Submit Quiz"):
        score = 0

        for i, q in enumerate(questions):
            if st.session_state.quiz_answers.get(i) == q["answer"]:
                score += 1

        st.session_state.quiz_results.append({
            "subject": subject,
            "score": score,
            "total": len(questions)
        })

        st.success(
            f"You scored {score} out of {len(questions)}!"
        )

        for i, q in enumerate(questions):
            if st.session_state.quiz_answers.get(i) == q["answer"]:
                st.write(f"✅ Question {i + 1}: Correct")
            else:
                st.write(
                    f"❌ Question {i + 1}: Correct answer: {q['answer']}"
                )

# Progress Tracker
elif page == "Progress Tracker":
    st.header("📊 Progress Tracker")

    st.subheader("Completed topics")

    if st.session_state.completed_topics:
        for topic in st.session_state.completed_topics:
            st.write(f"✅ {topic}")
    else:
        st.info("You have not completed any topics yet.")

    st.subheader("Quiz history")

    if st.session_state.quiz_results:
        for result in st.session_state.quiz_results:
            st.write(
                f"📘 {result['subject']}: "
                f"{result['score']}/{result['total']}"
            )
    else:
        st.info("Your quiz results will appear here.")

    if st.button("Reset progress"):
        st.session_state.completed_topics = []
        st.session_state.quiz_results = []
        st.session_state.quiz_answers = {}
        st.rerun()

# Footer
st.divider()
st.caption("EduAI | Learn. Practice. Improve. | Version 1.0")
