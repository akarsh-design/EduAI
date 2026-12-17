
import streamlit as st

# EduAI - Personal Study Assistant

st.set_page_config(
    page_title="EduAI - Study Assistant",
    page_icon="📚",
    layout="centered"
)

st.title("📚 EduAI")
st.subheader("Your Personal AI Study Assistant")

st.write(
    "Learn smarter, understand better "
    "and prepare confidently!"
)

st.divider()

st.sidebar.title("Study Settings")

grade = st.sidebar.selectbox(
    "Select your class",
    ["Class 6", "Class 7", "Class 8",
     "Class 9", "Class 10", "Class 11", "Class 12"]
)

subject = st.selectbox(
    "Choose your subject",
    ["Mathematics", "Science", "English",
     "Social Science", "Hindi", "Other"]
)

topic = st.text_input(
    "Enter your chapter or topic"
)

question = st.text_area(
    "What would you like help with?",
    placeholder="Type your study question here..."
)

if st.button("Submit Question"):
    if topic.strip() and question.strip():
        st.success("Your question has been received!")
        st.write("### Your Study Details")
        st.write("Class:", grade)
        st.write("Subject:", subject)
        st.write("Topic:", topic)
        st.write("Question:", question)

        st.info(
            "AI connection is our next development step!"
        )
    else:
        st.warning("Please enter your topic and question.")

st.divider()

st.caption("EduAI | Learn. Practice. Improve.")
