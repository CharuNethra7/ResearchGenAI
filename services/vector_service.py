import faiss
import numpy as np


class VectorService:

    def create_vector_store(self, embeddings):

        dimension = embeddings.shape[1]

        index = faiss.IndexFlatL2(dimension)

        index.add(np.array(embeddings))

        return index

    def search(self, index, query_embedding, chunks, top_k=3):

        distances, indices = index.search(
            np.array([query_embedding]),
            top_k
        )

        return [chunks[i] for i in indices[0]]