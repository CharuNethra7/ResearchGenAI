from sentence_transformers import SentenceTransformer


class EmbeddingService:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def create_embeddings(self, chunks):

        return self.model.encode(
            chunks,
            show_progress_bar=True
        )

    def create_query_embedding(self, query):

        return self.model.encode(query)