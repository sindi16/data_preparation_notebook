from pathlib import Path
import faiss
import pickle
import numpy as np


def save_faiss_index(embeddings, chunks, index_path, chunks_path):
    print("\n========== SAVING FAISS DATABASE ==========")

    # Convert embeddings to float32 numpy array
    embeddings = np.array(embeddings, dtype="float32")

    print(f"Embeddings shape: {embeddings.shape}")

    # Create output folders automatically
    index_path = Path(index_path)
    chunks_path = Path(chunks_path)

    print(f"Creating directory: {index_path.parent}")

    index_path.parent.mkdir(parents=True, exist_ok=True)
    chunks_path.parent.mkdir(parents=True, exist_ok=True)

    # Create FAISS index
    dimension = embeddings.shape[1]

    print(f"Vector dimension: {dimension}")

    index = faiss.IndexFlatL2(dimension)

    # Add vectors
    index.add(embeddings)

    print(f"Vectors added: {index.ntotal}")

    # Save FAISS index
    print(f"Saving index to:\n{index_path}")

    faiss.write_index(index, str(index_path))

    # Save chunks
    print(f"Saving chunks to:\n{chunks_path}")

    with open(chunks_path, "wb") as f:
        pickle.dump(chunks, f)

    print("\nSUCCESS!")
    print("FAISS index created successfully.")
    print("Chunks saved successfully.")
    print("===========================================")


# -------------------------
# Test
# -------------------------

if __name__ == "__main__":

    from app.utils.loader import (
        load_html_folder,
        load_products_csv
    )

    from app.utils.cleaner import clean_documents
    from app.utils.chunker import chunk_documents
    from app.services.embedder import create_embeddings

    from app.config import (
        INDEX_FILE,
        CHUNKS_FILE
    )

    print("Loading documents...")

    dermnet_docs = load_html_folder("data/raw/dermnet")
    mayo_docs = load_html_folder("data/raw/mayo")
    ingredient_docs = load_html_folder("data/raw/ingredients")
    product_docs = load_products_csv("data/raw/products/dataset.csv")

    all_docs = (
        dermnet_docs
        + mayo_docs
        + ingredient_docs
        + product_docs
    )

    print(f"Documents: {len(all_docs)}")

    cleaned_docs = clean_documents(all_docs)

    chunks = chunk_documents(cleaned_docs)

    print(f"Chunks: {len(chunks)}")

    embeddings = create_embeddings(chunks)

    save_faiss_index(
        embeddings,
        chunks,
        INDEX_FILE,
        CHUNKS_FILE
    )