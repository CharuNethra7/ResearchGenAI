import faiss
import numpy as np


def create_vector_store(embeddings):
    """
    Create a FAISS index from embeddings.
    """

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(np.array(embeddings))

    return index

def search_similar_chunks(index, query_embedding, chunks, top_k=3):
    """
    Search for the most similar chunks.
    """

    distances, indices = index.search(
        np.array([query_embedding]),
        top_k
    )

    results = []

    for idx in indices[0]:
        results.append(chunks[idx])

    return results