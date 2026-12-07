import streamlit as st


def chat_box():

    question = st.chat_input(
        "Ask a question about your paper..."
    )

    return question