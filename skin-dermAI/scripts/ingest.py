print("=" * 60)
print("DERMAI INGEST STARTED")
print("=" * 60)


from app.utils.loader import (
    load_html_folder,
    load_products_csv
)

from app.utils.cleaner import clean_documents
from app.utils.chunker import chunk_documents

from app.services.embedder import create_embeddings
from app.services.vector_store import save_faiss_index

from app.config import INDEX_FILE, CHUNKS_FILE



print("\n[1] LOADING DATA")


dermnet_docs = load_html_folder(
    "data/raw/dermnet"
)

print("DermNet documents:", len(dermnet_docs))


mayo_docs = load_html_folder(
    "data/raw/mayo"
)

print("Mayo documents:", len(mayo_docs))


ingredient_docs = load_html_folder(
    "data/raw/ingredients"
)

print("Ingredient documents:", len(ingredient_docs))


product_docs = load_products_csv(
    "data/raw/products/dataset.csv"
)

print("Product documents:", len(product_docs))



all_docs = (
    dermnet_docs
    + mayo_docs
    + ingredient_docs
    + product_docs
)


print("\nTOTAL DOCUMENTS:")
print(len(all_docs))



print("\n[2] CLEANING DATA")


clean_docs = clean_documents(all_docs)


print("Clean documents:")
print(len(clean_docs))



print("\n[3] CREATING CHUNKS")


chunks = chunk_documents(clean_docs)


print("Total chunks:")
print(len(chunks))


print("Example chunk:")
print(chunks[0]["text"][:300])



print("\n[4] CREATING EMBEDDINGS")


embeddings = create_embeddings(chunks)


print("Embeddings created:")
print(len(embeddings))



print("\n[5] SAVING VECTOR DATABASE")


print("Index location:")
print(INDEX_FILE)

print("Chunks location:")
print(CHUNKS_FILE)



save_faiss_index(
    embeddings,
    chunks,
    INDEX_FILE,
    CHUNKS_FILE
)



print("\n==============================")
print("INGEST FINISHED SUCCESSFULLY")
print("==============================")