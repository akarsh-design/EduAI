
import streamlit as st

st.set_page_config(
    page_title="EduAI | Your Study Assistant",
    page_icon="📚",
    layout="wide"
)

# -------------------------------
# EDUAI CLASS 10 CBSE - VERSION 1.5
# -------------------------------

st.title("📚 EduAI")
st.subheader("Learn. Practice. Improve.")
st.caption("Your personal Class 10 study companion")

# STUDY MATERIAL
notes = {
    "Mathematics": {
        "Real Numbers": """
### Fundamental Theorem of Arithmetic
Every composite number can be expressed as a product of primes uniquely, apart from the order of the factors.

### Important concepts
- Euclid's Division Algorithm
- HCF and LCM
- Prime factorisation
- Irrational numbers
""",
        "Polynomials": """
### What is a polynomial?
An expression containing variables with non-negative integer powers.

### Important concepts
- Zeroes of a polynomial
- Relationship between zeroes and coefficients
- Division algorithm for polynomials
""",
        "Quadratic Equations": """
### Standard form
ax² + bx + c = 0, where a ≠ 0.

### Quadratic formula
x = (-b ± √(b² - 4ac)) / 2a

### Discriminant
D = b² - 4ac

- D > 0: Two distinct real roots.
- D = 0: Two equal real roots.
- D < 0: No real roots.
"""
    },
    "Science": {
        "Life Processes": """
### Main life processes
1. Nutrition
2. Respiration
3. Transportation
4. Excretion

### Important points
- Photosynthesis prepares food in green plants.
- Respiration releases energy from food.
- The human heart pumps blood throughout the body.
- Kidneys help remove metabolic wastes.
""",
        "Electricity": """
### Important formulas
- V = IR
- P = VI
- P = I²R
- P = V²/R

### SI units
- Current: Ampere
- Potential difference: Volt
- Resistance: Ohm
- Power: Watt
""",
        "Chemical Reactions": """
### Types of chemical reactions
- Combination
- Decomposition
- Displacement
- Double displacement
- Oxidation and reduction

Always balance a chemical equation to maintain the conservation of mass.
"""
    },
    "Social Science": {
        "Nationalism in Europe": """
### Important concepts
- Rise of nationalism
- French Revolution
- Unification of Germany
- Unification of Italy
- The role of culture in nationalism

Nationalism created a sense of collective identity among people.
""",
        "Resources and Development": """
### Types of resources
- Natural resources
- Human-made resources
- Human resources

### Resource planning
1. Identification and inventory of resources.
2. Developing a planning structure.
3. Matching resource development with national plans.
""",
        "Power Sharing": """
### Why is power sharing important?
- Reduces social conflict.
- Strengthens democracy.
- Promotes political stability.

Power can be shared among different organs and levels of government.
"""
    },
    "English": {
        "Reading Skills": """
### Reading comprehension
- Read the passage carefully.
- Identify the central idea.
- Find supporting details.
- Answer using evidence from the passage.
""",
        "Writing Skills": """
### Writing essentials
- Follow the required format.
- Use clear and appropriate language.
- Organise ideas into paragraphs.
- Check grammar and spelling.
""",
        "Grammar": """
### Grammar revision
- Tenses
- Modals
- Determiners
- Reported speech
- Subject-verb agreement
"""
    },
    "Artificial Intelligence": {
        "Introduction to AI": """
### What is Artificial Intelligence?
AI is the ability of computer systems to perform tasks that normally require human intelligence.

### Three important domains
- Data
- Computer Vision
- Natural Language Processing
""",
        "Machine Learning": """
Machine Learning is a branch of AI in which computers learn patterns from data.

### Main types
- Supervised learning
- Unsupervised learning
- Reinforcement learning
""",
        "AI Ethics": """
### Responsible AI
- Fairness
- Privacy
- Transparency
- Accountability
- Safety

AI systems should be designed and used responsibly.
"""
    }
}

# QUIZ BANK
quizzes = {
    "Mathematics": [
        ("What is the degree of 5x² + 3x + 7?",
         ["1", "2", "3", "0"], "2",
         "The highest power of x is 2."),
        ("What is the discriminant of ax² + bx + c = 0?",
         ["b² + 4ac", "b² - 4ac", "2a", "a + b + c"],
         "b² - 4ac", "The discriminant is D = b² - 4ac."),
        ("Which of these is irrational?",
         ["2", "4", "√2", "9"],
         "√2", "√2 cannot be expressed as a ratio of integers.")
    ],
    "Science": [
        ("Which gas is used in aerobic respiration?",
         ["Nitrogen", "Oxygen", "Hydrogen", "Helium"],
         "Oxygen", "Oxygen helps release energy from food."),
        ("What is the SI unit of electric current?",
         ["Volt", "Ohm", "Ampere", "Watt"],
         "Ampere", "Electric current is measured in amperes."),
        ("Which organ filters blood to form urine?",
         ["Heart", "Lungs", "Kidneys", "Stomach"],
         "Kidneys", "Kidneys filter blood and help form urine.")
    ],
    "Social Science": [
        ("In which country did the French Revolution begin?",
         ["Germany", "France", "Italy", "Russia"],
         "France", "The French Revolution began in France."),
        ("What is a major feature of democracy?",
         ["Hereditary rule", "People's participation",
          "Military rule", "One-party dictatorship"],
         "People's participation",
         "Democracy involves participation by citizens."),
        ("Which is a natural resource?",
         ["Road", "Bridge", "Water", "Machine"],
         "Water", "Water is a naturally occurring resource.")
    ],
    "English": [
        ("Which word is a noun?",
         ["Quickly", "Beautiful", "Honesty", "Run"],
         "Honesty", "Honesty names a quality and is a noun."),
        ("Choose the correct sentence.",
         ["She go to school.", "She goes to school.",
          "She going school.", "She gone school."],
         "She goes to school.",
         "A singular subject takes 'goes' in the simple present."),
        ("Which is a synonym of 'rapid'?",
         ["Slow", "Fast", "Weak", "Late"],
         "Fast", "Rapid means fast.")
    ],
    "Artificial Intelligence": [
        ("What does AI stand for?",
         ["Automated Internet", "Artificial Intelligence",
          "Advanced Information", "Applied Interface"],
         "Artificial Intelligence", "AI means Artificial Intelligence."),
        ("Which is a branch of AI?",
         ["Machine Learning", "Word Processing",
          "Web Browsing", "File Storage"],
         "Machine Learning", "Machine Learning is a branch of AI."),
        ("Which is an AI ethics principle?",
         ["Privacy", "Deception", "Discrimination", "Secrecy"],
         "Privacy", "Protecting people's privacy is important in AI.")
    ]
}

# SESSION DATA
if "completed" not in st.session_state:
    st.session_state.completed = []

if "results" not in st.session_state:
    st.session_state.results = []

if "last_quiz" not in st.session_state:
    st.session_state.last_quiz = None

# SIDEBAR
st.sidebar.title("📚 EduAI")
st.sidebar.caption("Class 10 CBSE")

subject = st.sidebar.selectbox(
    "Select subject",
    list(notes.keys())
)

page = st.sidebar.radio(
    "Choose section",
    [
        "Dashboard",
        "Smart Notes",
        "Practice Quiz",
        "Study Planner",
        "Progress Tracker"
    ]
)

# DASHBOARD
if page == "Dashboard":
    st.header("🏠 Your Study Dashboard")

    st.success("Welcome to EduAI! Your learning journey starts here.")

    col1, col2, col3 = st.columns(3)

    col1.metric("Subjects", len(notes))
    col2.metric("Topics available", sum(len(v) for v in notes.values()))
    col3.metric("Completed topics", len(st.session_state.completed))

    st.subheader("Your subjects")

    for name, topics in notes.items():
        st.write(f"📘 **{name}** — {len(topics)} topics")

    st.info("Use the sidebar to open notes, attempt quizzes and track your progress.")

# SMART NOTES
elif page == "Smart Notes":
    st.header("📖 Smart Notes")
    st.write(f"Subject: **{subject}**")

    topic = st.selectbox(
        "Choose a chapter or topic",
        list(notes[subject].keys())
    )

    st.markdown(notes[subject][topic])

    topic_id = f"{subject} - {topic}"

    if topic_id in st.session_state.completed:
        st.success("✅ You have completed this topic.")
    elif st.button("Mark as completed"):
        st.session_state.completed.append(topic_id)
        st.success("Topic completed!")

# QUIZ
elif page == "Practice Quiz":
    st.header("📝 Practice Quiz")
    st.write(f"Subject: **{subject}**")
    st.caption("Answer all questions and submit to see your result.")

    questions = quizzes[subject]

    with st.form("quiz_form"):
        answers = []

        for i, q in enumerate(questions):
            st.write(f"**Q{i + 1}. {q[0]}**")
            answer = st.radio(
                "Select your answer",
                q[1],
                index=None,
                key=f"{subject}_{i}"
            )
            answers.append(answer)

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:
        score = sum(
            answers[i] == q[2]
            for i, q in enumerate(questions)
        )

        st.session_state.last_quiz = {
            "subject": subject,
            "score": score,
            "total": len(questions),
            "answers": answers
        }

        st.session_state.results.append({
            "subject": subject,
            "score": score,
            "total": len(questions)
        })

    if st.session_state.last_quiz:
        result = st.session_state.last_quiz

        if result["subject"] == subject:
            st.divider()
            st.subheader("Your result")

            st.metric(
                "Score",
                f"{result['score']} / {result['total']}"
            )

            st.progress(result["score"] / result["total"])

            for i, q in enumerate(questions):
                if result["answers"][i] == q[2]:
                    st.success(f"Q{i + 1}: Correct! {q[3]}")
                else:
                    st.error(
                        f"Q{i + 1}: Correct answer: {q[2]}. {q[3]}"
                    )

# PROGRESS TRACKER 
# STUDY PLANNER
elif page == "Study Planner":
    st.header("📅 Your Study Planner")
    st.write("Organise your daily learning goals.")

    with st.form("add_task_form"):
        task_name = st.text_input("What do you want to study?")
        
        task_subject = st.selectbox(
            "Choose subject",
            list(notes.keys())
        )

        duration = st.selectbox(
            "Study duration",
            ["15 minutes", "30 minutes", "45 minutes",
             "1 hour", "1.5 hours", "2 hours"]
        )

        add_task = st.form_submit_button("Add study task")

    if add_task:
        if task_name.strip():
            st.session_state.planner_tasks.append({
                "name": task_name.strip(),
                "subject": task_subject,
                "duration": duration,
                "done": False
            })
            st.success("Study task added!")
        else:
            st.warning("Please enter a task name.")

    st.divider()
    st.subheader("Your study tasks")

    if not st.session_state.planner_tasks:
        st.info("No tasks yet. Add your first study task above.")
    else:
        completed_count = sum(
            task["done"]
            for task in st.session_state.planner_tasks
        )

        total_count = len(st.session_state.planner_tasks)

        st.progress(completed_count / total_count)
        st.write(
            f"Completed {completed_count} of {total_count} tasks."
        )

        for i, task in enumerate(st.session_state.planner_tasks):
            col1, col2 = st.columns([4, 1])

            with col1:
                task["done"] = st.checkbox(
                    f"{task['name']} — {task['subject']} "
                    f"({task['duration']})",
                    value=task["done"],
                    key=f"planner_task_{i}"
                )

            with col2:
                if st.button("Delete", key=f"delete_task_{i}"):
                    st.session_state.planner_tasks.pop(i)
                    st.rerun()

elif page == "Progress Tracker":
    st.header("📊 Your Progress")

    st.metric(
        "Topics completed",
        len(st.session_state.completed)
    )

    st.subheader("Completed topics")

    if st.session_state.completed:
        for topic in st.session_state.completed:
            st.write(f"✅ {topic}")
    else:
        st.info("No completed topics yet.")

    st.divider()
    st.subheader("Quiz history")

    if st.session_state.results:
        for result in st.session_state.results:
            st.write(
                f"📘 {result['subject']}: "
                f"{result['score']}/{result['total']}"
            )
    else:
        st.info("Your quiz results will appear here.")
if "planner_tasks" not in st.session_state:
    st.session_state.planner_tasks = []
# FOOTER
st.divider()
st.caption("EduAI | Learn. Practice. Improve. | Version 1.5")
