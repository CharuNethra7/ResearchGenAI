import streamlit as st


def show_sidebar():
    with st.sidebar:

        st.title("🤖 ResearchGenAI")

        st.markdown("---")

        st.write("### Project Status")

        st.success("✅ PDF Upload")

        st.success("✅ Chunking")

        st.success("✅ Embeddings")

        st.success("✅ FAISS")

        st.success("✅ Ollama")

        st.info("🚀 RAG Pipeline")

        st.markdown("---")

        st.write("Developed by")

        st.write("Charu Nethra")