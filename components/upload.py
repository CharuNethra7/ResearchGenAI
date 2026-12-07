import streamlit as st
from pathlib import Path


def upload_pdf():

    uploaded_file = st.file_uploader(
        "📄 Upload Research Paper",
        type=["pdf"]
    )

    if uploaded_file is None:
        return None

    upload_folder = Path("uploaded_papers")
    upload_folder.mkdir(exist_ok=True)

    file_path = upload_folder / uploaded_file.name

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path