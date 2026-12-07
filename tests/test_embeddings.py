from utils.pdf_loader import extract_text
from utils.text_splitter import split_text
from utils.embeddings import create_embeddings

# Read PDF
text, pages = extract_text("sample.pdf")

# Split into chunks
chunks = split_text(text)

# Create embeddings
embeddings = create_embeddings(chunks)

print()

print("Total Chunks:", len(chunks))

print()

print("Embedding Shape:")

print(embeddings.shape)

print()

print("First Embedding (First 10 Values):")

print(embeddings[0][:10])