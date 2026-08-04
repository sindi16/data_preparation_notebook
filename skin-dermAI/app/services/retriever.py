import faiss
import pickle
import numpy as np

from sentence_transformers import SentenceTransformer

from app.config import (
    INDEX_FILE,
    CHUNKS_FILE,
    EMBEDDING_MODEL
)

# Load embedding model
model = SentenceTransformer(
    EMBEDDING_MODEL
)


# Load FAISS index
def load_index():

    index = faiss.read_index(
        str(INDEX_FILE)
    )

    with open(CHUNKS_FILE, "rb") as f:
        chunks = pickle.load(f)

    return index, chunks


# def retrieve(query, top_k=4):

#     query = query.strip().lower()

#     if len(query) < 3:
#         return []

#     index, chunks = load_index()

#     query_embedding = model.encode([query])

#     query_embedding = np.array(
#         query_embedding,
#         dtype="float32"
#     )

#     distances, indices = index.search(
#         query_embedding,
#         top_k
#     )

#     results = []

#     for idx in indices[0]:

#         if idx == -1:
#             continue

#         results.append(chunks[idx])

#         if len(results) >= top_k:
#             break

#     return results

def retrieve(query, top_k=4):
    query = query.strip().lower()
    if len(query) < 3:
        return []

    index, chunks = load_index()

    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding, dtype="float32")

    # REMOVE this line - don't normalize query
    # faiss.normalize_L2(query_embedding)

    distances, indices = index.search(query_embedding, top_k)

    results = []
    for idx in indices[0]:
        if idx == -1:
            continue
        results.append(chunks[idx])
        if len(results) >= top_k:
            break

    return results


"""
if __name__ == "__main__":

    query = "How can I treat acne?"

    results = retrieve(
        query,
        top_k=3
    )

    print("\\nQUESTION:")
    print(query)

    print("\\nRESULTS:\\n")

    for i, result in enumerate(results, start=1):

        print(f"\\n--- Result {i} ---\\n")

        print(result["text"])
"""