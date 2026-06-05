import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DATA_PATH = os.path.join(BASE_DIR, "data/raw/recipes.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data/processed/recipes_clean.json")
CHUNKS_PATH = os.path.join(BASE_DIR, "data/processed/chunks.json")
EMBEDDINGS_PATH = os.path.join(BASE_DIR, "data/processed/embeddings.npy")

FAISS_INDEX_PATH = os.path.join(
    BASE_DIR,
    "data/processed/faiss.index"
)

MODEL_NAME = "all-MiniLM-L6-v2"