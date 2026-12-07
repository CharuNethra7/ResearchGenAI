from services.embedding_service import EmbeddingService
from services.vector_service import VectorService
from services.llm_service import LLMService
class RAGService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_service = VectorService()
        self.llm_service = LLMService()
    def build_index(self, chunks):
        embeddings = self.embedding_service.create_embeddings(chunks)
        index = self.vector_service.create_vector_store(
            embeddings
        )
        return index
    def answer(self, question, index, chunks):
        query_embedding = self.embedding_service.create_query_embedding(
            question
        )
        retrieved_chunks = self.vector_service.search(
            index,
            query_embedding,
            chunks
        )
        context = "\n\n".join(retrieved_chunks)
        answer = self.llm_service.ask(
            context,
            question
        )
        return answer, retrieved_chunks