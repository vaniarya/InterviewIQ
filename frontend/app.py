import streamlit as st
from backend.api import generate_response

st.title("InterviewIQ")

if st.button("Start Assessment"):
    st.session_state.current_question = generate_response(
        "Ask a beginner AI interview question."
    )

if "current_question" in st.session_state:
    st.write(st.session_state.current_question)

    user_answer = st.text_area("Your answer")

    if st.button("Evaluate"):
        feedback = generate_response(
            f"""
            Interview Question: {st.session_state.current_question}

            Candidate's Answer:
            {user_answer}

            Evaluate this answer like an interviewer.
            Give strengths, weaknesses, and suggestions for improvement.
            """
        )

        st.write(feedback)