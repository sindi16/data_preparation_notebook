from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.utils.loader import (
    load_html_folder,
    load_products_csv
)

from app.utils.cleaner import clean_documents


# Split documents into smaller chunks
def chunk_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = []

    for doc in documents:

        text_chunks = splitter.split_text(doc["text"])

        for chunk in text_chunks:

            chunks.append({
                "source": doc["source"],
                "text": chunk
            })

    return chunks


if __name__ == "__main__":

    # Load all datasets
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

    print(f"Total chunks: {len(chunks)}")

    print("\nFirst chunk:\n")

    print(chunks[0]["text"])