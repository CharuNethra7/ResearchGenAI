from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(text):
    """
    Split extracted text into smaller chunks for RAG.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        length_function=len
    )

    chunks = splitter.split_text(text)

    return chunks