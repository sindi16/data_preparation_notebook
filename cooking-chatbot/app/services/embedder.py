from sentence_transformers import SentenceTransformer
import numpy as np
import faiss



#every recipe = vector
#indexed for fast similarity search
# ------------------------------------------------------------
# 🧠 EMBEDDER CLASS
# ------------------------------------------------------------
class Embedder:

    def __init__(self, model_name):

        self.model = SentenceTransformer(model_name)

    # --------------------------------------------------------
    # 🔹 TEXT → EMBEDDINGS
    # --------------------------------------------------------
    def encode(self, texts):

        embeddings = self.model.encode(texts)

        # IMPORTANT FOR FAISS
        return np.array(
            embeddings,
            dtype="float32"
        )

    # --------------------------------------------------------
    # 🔹 SAVE EMBEDDINGS
    # --------------------------------------------------------
    def save(self, embeddings, path):

        np.save(path, embeddings)

    # --------------------------------------------------------
    # 🔹 LOAD EMBEDDINGS
    # --------------------------------------------------------
    def load(self, path):

        return np.load(path)

    # --------------------------------------------------------
    # 🔹 CREATE FAISS INDEX
    # --------------------------------------------------------
    def create_faiss_index(
        self,
        embeddings
    ):

        dimension = embeddings.shape[1]

        index = faiss.IndexFlatL2(dimension)

        index.add(embeddings)

        return index

    # --------------------------------------------------------
    # 🔹 SAVE FAISS INDEX
    # --------------------------------------------------------
    def save_faiss_index(
        self,
        index,
        path
    ):

        faiss.write_index(index, path)

    # --------------------------------------------------------
    # 🔹 LOAD FAISS INDEX
    # --------------------------------------------------------
    def load_faiss_index(
        self,
        path
    ):

        return faiss.read_index(path)
