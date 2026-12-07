from utils.pdf_loader import extract_text

text = extract_text("sample.pdf")

print(text[:1000])