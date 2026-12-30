
import os
import streamlit as st
from openai import (
    OpenAI,
    AuthenticationError,
    RateLimitError,
    APIConnectionError,
    APIStatusError
)

# ==================================
# EDUAI CONFIGURATION
# ==================================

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

# ==================================
# SECURE API CONFIGURATION
# ==================================

api_key = os.getenv("OPENAI_API_KEY", "")

try:
    api_key = api_key or st.secrets.get(
        "OPENAI_API_KEY", ""
    )
except Exception:
    pass

try:
    model = st.secrets.get(
        "OPENAI_MODEL",
        os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    )
except Exception:
    model = os.getenv(
        "OPENAI_MODEL", "gpt-4.1-mini"
    )

# ==================================
# LEARNING PREFERENCES
# ==================================

st.divider()

grade = st.selectbox(
    "Select your class",
    [
        "Class 6",
        "Class 7",
        "Class 8",
        "Class 9",
        "Class 10",
        "Class 11",
        "Class 12",
        "College",
        "Other"
    ]
)

subject = st.selectbox(
    "Choose your subject",
    [
        "Mathematics",
        "Science",
        "English",
        "Social Science",
        "Computer Science",
        "Other"
    ]
)

st.divider()

# ==================================
# AI STUDY ASSISTANT
# ==================================

st.subheader("Ask EduAI")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display conversation history

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input

prompt = st.chat_input(
    "Ask a question about your studies..."
)

if prompt:

    if not api_key:
        st.error(
            "API key is missing. "
            "Please configure OPENAI_API_KEY "
            "in Streamlit Secrets."
        )

    else:

        try:
            client = OpenAI(api_key=api_key)

            instructions = f"""
            You are EduAI, a helpful educational tutor.

            Learner level: {grade}
            Subject: {subject}

            Your responsibilities:

            1. Explain concepts clearly and accurately.
            2. Use step-by-step explanations.
            3. Give suitable examples.
            4. Encourage independent thinking.
            5. Adapt explanations to the learner's level.
            6. Create practice questions when requested.
            7. Be patient, respectful and age-appropriate.
            8. Never invent facts or pretend to know
               something you do not know.
            """

            # Prepare conversation input

            conversation = (
                st.session_state.messages
                + [{"role": "user", "content": prompt}]
            )

            with st.chat_message("user"):
                st.markdown(prompt)

            with st.chat_message("assistant"):

                with st.spinner("EduAI is thinking..."):

                    response = client.responses.create(
                        model=model,
                        instructions=instructions,
                        input=conversation
                    )

                    answer = response.output_text

                    if not answer:
                        raise ValueError(
                            "The AI returned an empty response."
                        )

                    st.markdown(answer)

            # Save messages only after successful response

            st.session_state.messages.append({
                "role": "user",
                "content": prompt
            })

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except AuthenticationError:
            st.error(
                "Authentication failed. "
                "Check your API key in Streamlit Secrets."
            )

        except RateLimitError:
            st.error(
                "API usage limit reached. "
                "Check your account usage and billing."
            )

        except APIConnectionError:
            st.error(
                "Connection problem. "
                "Please check your internet connection."
            )

        except APIStatusError as e:
            st.error(
                f"OpenAI API returned an error "
                f"(HTTP {e.status_code})."
            )

        except Exception as e:
            st.error("EduAI encountered an unexpected error.")
            st.code(str(e))

# ==================================
# FOOTER
# ==================================

st.divider()

st.caption(
    "EduAI | Learn. Practice. Improve."
)
