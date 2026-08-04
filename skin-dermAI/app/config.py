from pathlib import Path


# Project root
BASE_DIR = Path(__file__).resolve().parent.parent


# ======================
# Data folders
# ======================

RAW_DATA_DIR = BASE_DIR / "data" / "raw"

DERMNET_DIR = RAW_DATA_DIR / "dermnet"
MAYO_DIR = RAW_DATA_DIR / "mayo"
INGREDIENTS_DIR = RAW_DATA_DIR / "ingredients"
PRODUCTS_FILE = RAW_DATA_DIR / "products" / "dataset.csv"


# ======================
# Processed data
# ======================

CLEANED_DIR = BASE_DIR / "data" / "cleaned"
CHUNKS_DIR = BASE_DIR / "data" / "chunks"


# ======================
# Vector Store
# ======================

VECTOR_STORE_DIR = (
    BASE_DIR
    / "vector_store"
    / "faiss_index"
)

INDEX_FILE = VECTOR_STORE_DIR / "skincare.index"

CHUNKS_FILE = VECTOR_STORE_DIR / "chunks.pkl"


# ======================
# Embedding Model
# ======================

EMBEDDING_MODEL = (
    "sentence-transformers/all-MiniLM-L6-v2"
)