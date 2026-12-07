import streamlit as st

from components.sidebar import show_sidebar
from components.upload import upload_pdf
from components.chat import chat_box
from agents.paper_agent import PaperAgent

st.set_page_config(
    page_title="ResearchGenAI",
    page_icon="🤖",
    layout="wide"
)

show_sidebar()

st.title("📚 ResearchGenAI")

# -----------------------------
# Initialize Session State FIRST
# -----------------------------

if "agent" not in st.session_state:
    st.session_state.agent = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------
# NOW display previous messages
# -----------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -----------------------------
# Upload PDF
# -----------------------------

pdf_path = upload_pdf()

if pdf_path is not None:

    if st.session_state.agent is None:

        with st.spinner("Creating AI Knowledge Base..."):
            st.session_state.agent = PaperAgent(pdf_path)

        st.success("✅ Paper processed successfully!")

# -----------------------------
# Chat
# -----------------------------

question = chat_box()

if question:

    if st.session_state.agent is None:

        st.warning("Please upload a PDF first.")

    else:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": question
            }
        )

        with st.chat_message("user"):
            st.markdown(question)

        with st.spinner("Thinking..."):

            answer = st.session_state.agent.answer(question)

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.markdown(answer)