import fitz


def extract_text(pdf_path):

    document = fitz.open(pdf_path)

    text = ""

    page_count = len(document)

    for page in document:
        text += page.get_text()

    document.close()

    return text, page_count