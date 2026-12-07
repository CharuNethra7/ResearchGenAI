from utils.pdf_loader import extract_text
from utils.text_splitter import split_text
from services.rag_service import RAGService
class PaperAgent:
    def __init__(self, pdf_path):
        text, _ = extract_text(pdf_path)
        self.chunks = split_text(text)
        self.rag = RAGService()
        self.index = self.rag.build_index(
            self.chunks
        )
    def answer(self, question):
        answer, sources = self.rag.answer(
            question,
            self.index,
            self.chunks
        )
        return answer