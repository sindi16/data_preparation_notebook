from app.config import (
    RAW_DATA_PATH,
    PROCESSED_DATA_PATH,
    CHUNKS_PATH,
    EMBEDDINGS_PATH,
    FAISS_INDEX_PATH,
    MODEL_NAME
)

from app.utils.loader import (
    load_csv,
    clean_data,
    save_json
)

from app.utils.chunker import create_chunks
from app.services.embedder import Embedder

import json


# ------------------------------------------------------------
# 🚀 MAIN PIPELINE
# ------------------------------------------------------------
def main():

    # 🔹 1. LOAD DATASET
    print("Loading dataset...")

    df = load_csv(RAW_DATA_PATH)

    # 🔹 2. CLEAN DATA
    print("Cleaning data...")

    recipes = clean_data(df)

    save_json(
        recipes,
        PROCESSED_DATA_PATH
    )

    print(
        f"Saved cleaned data: {len(recipes)} recipes"
    )

    # 🔹 3. CREATE CHUNKS
    print("Creating chunks...")

    chunks = create_chunks(recipes)

    with open(
        CHUNKS_PATH,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            chunks,
            f,
            indent=4
        )

    print(
        f"Saved chunks: {len(chunks)} chunks"
    )

    # 🔹 4. CREATE EMBEDDINGS
    print("Creating embeddings...")

    embedder = Embedder(MODEL_NAME)

    embeddings = embedder.encode(chunks)

    # 🔹 save embeddings
    embedder.save(
        embeddings,
        EMBEDDINGS_PATH
    )

    print("Embeddings saved!")

    # --------------------------------------------------------
    # 🔥 CREATE FAISS INDEX
    # --------------------------------------------------------
    print("Creating FAISS index...")

    index = embedder.create_faiss_index(
        embeddings
    )

    embedder.save_faiss_index(
        index,
        FAISS_INDEX_PATH
    )

    print("FAISS index saved!")

    print(
        "✅ Pipeline completed successfully!"
    )


# ------------------------------------------------------------
# ▶️ RUN SCRIPT
# ------------------------------------------------------------
if __name__ == "__main__":
    main()
