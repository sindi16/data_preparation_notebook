from sentence_transformers import SentenceTransformer
#Job: Convert text into vectors

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# Convert chunks into embeddings
def create_embeddings(chunks):

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        show_progress_bar=True
    )

    return embeddings

from app.utils.loader import (
    load_html_folder,
    load_products_csv
)

from app.utils.cleaner import clean_documents
from app.utils.chunker import chunk_documents


if __name__ == "__main__":

    # Load
    dermnet_docs = load_html_folder(
        "data/raw/dermnet"
    )

    mayo_docs = load_html_folder(
        "data/raw/mayo"
    )

    ingredient_docs = load_html_folder(
        "data/raw/ingredients"
    )

    product_docs = load_products_csv(
        "data/raw/products/dataset.csv"
    )

    # Merge
    all_docs = (
        dermnet_docs
        + mayo_docs
        + ingredient_docs
        + product_docs
    )

    # Clean
    cleaned_docs = clean_documents(all_docs)

    # Chunk
    chunks = chunk_documents(cleaned_docs)

    # Embed
    embeddings = create_embeddings(chunks)

    print(f"Chunks: {len(chunks)}")

    print(f"Embeddings: {len(embeddings)}")

    print(f"Vector size: {len(embeddings[0])}")