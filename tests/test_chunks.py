from utils.pdf_loader import extract_text
from utils.text_splitter import split_text

text, pages = extract_text("sample.pdf")

chunks = split_text(text)

print("Total Chunks:", len(chunks))

print()

print(chunks[0])