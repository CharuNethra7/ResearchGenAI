import streamlit as st

st.set_page_config(
    page_title="ResearchGenAI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ResearchGenAI")

st.subheader("Multi-Agent AI Research Assistant")

st.write(
    """
Welcome to ResearchGenAI!

This application will help you:

- 📄 Analyze research papers
- 🧠 Find research gaps
- 💬 Ask questions from papers
- 📋 Generate project plans
- 💻 Generate starter code
- 📝 Generate reports
- 📊 Generate presentations
"""
)

st.success("Project setup completed successfully!")