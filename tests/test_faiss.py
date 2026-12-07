from utils.pdf_loader import extract_text
from utils.text_splitter import split_text
from utils.embeddings import (
    create_embeddings,
    create_query_embedding
)
from utils.vectorstore import (
    create_vector_store,
    search_similar_chunks
)

# Read PDF
text, pages = extract_text("sample.pdf")

# Split into chunks
chunks = split_text(text)

# Create embeddings
embeddings = create_embeddings(chunks)

# Create FAISS index
index = create_vector_store(embeddings)

# User question
query = "What dataset was used?"

query_embedding = create_query_embedding(query)

results = search_similar_chunks(
    index,
    query_embedding,
    chunks,
    top_k=3
)

print("\nTop Matching Chunks:\n")

for i, chunk in enumerate(results, start=1):
    print(f"--- Chunk {i} ---")
    print(chunk[:500])
    print()