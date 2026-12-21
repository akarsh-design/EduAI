

import os
import streamlit as st
from openai import OpenAI

# EduAI configuration
st.set_page_config(
    page_title="EduAI - AI Study Assistant",
    page_icon="📚",
    layout="centered"
)

st.title("📚 EduAI")
st.subheader("Your Personal AI Study Assistant")

st.write(
    "Learn smarter, understand better "
    "and prepare confidently."
)

# Secure API configuration
api_key = os.getenv("OPENAI_API_KEY", "")

try:
    api_key = api_key or st.secrets["OPENAI_API_KEY"]
except Exception:
    pass

try:
    model = st.secrets["OPENAI_MODEL"]
except Exception:
    model = "gpt-6.3-astra"

st.divider()

# Learning preferences
grade = st.selectbox(
    "Select your class",
    ["Class 6", "Class 7", "Class 8",
     "Class 9", "Class 10", "Class 11",
     "Class 12", "College", "Other"]
)

subject = st.selectbox(
    "Choose your subject",
    ["Mathematics", "Science", "English",
     "Social Science", "Computer Science",
     "Other"]
)

st.divider()

st.subheader("Ask EduAI")

# Store conversation during the session
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input(
    "Ask a question about your studies..."
)

if prompt:

    if not api_key:
        st.warning(
            "AI connection is not configured yet. "
            "EduAI is waiting for its secure API setup."
        )

    else:
        try:
            client = OpenAI(api_key=api_key)

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            with st.chat_message("user"):
                st.markdown(prompt)

            instructions = f"""
            You are EduAI, a helpful educational tutor.

            Learner level: {grade}
            Subject: {subject}

            Explain concepts clearly and accurately.
            Use step-by-step explanations.
            Encourage independent thinking.
            Give examples when useful.
            Do not simply provide answers when
            teaching requires an explanation.
            """

            with st.chat_message("assistant"):
                with st.spinner("EduAI is thinking..."):

                    response = client.responses.create(
                        model=model,
                        instructions=instructions,
                        input=st.session_state.messages
                    )

                    answer = response.output_text
                    st.markdown(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception:
            st.error(
                "We couldn't complete your request. "
                "Please check the API configuration "
                "and try again."
            )

st.divider()

st.caption(
    "EduAI | Learn. Practice. Improve."
)
