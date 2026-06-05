from flask import Flask, request, jsonify
from flask_cors import CORS
import json
import numpy as np

from app.config import CHUNKS_PATH, EMBEDDINGS_PATH, MODEL_NAME
from app.services.embedder import Embedder
from app.services.llm import OllamaLLM

app = Flask(__name__)
CORS(app)

print("🚀 Loading data...")

# ------------------------------------------------------------
# LOAD DATA
# ------------------------------------------------------------
with open(CHUNKS_PATH, "r", encoding="utf-8") as f:
    chunks = json.load(f)

embeddings = np.load(EMBEDDINGS_PATH)

with open("data/processed/recipes_clean.json", "r", encoding="utf-8") as f:
    recipes = json.load(f)

embedder = Embedder(MODEL_NAME)
llm = OllamaLLM("phi3")   # or mistral / llama3

print("✅ Backend ready")


# ------------------------------------------------------------
# COSINE SIMILARITY
# ------------------------------------------------------------
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# ------------------------------------------------------------
# SEARCH FUNCTION
# ------------------------------------------------------------
def search_recipes(query, max_time=None):

    query_embedding = embedder.encode([query])[0]

    similarities = []

    for i, emb in enumerate(embeddings):

        recipe = recipes[i]

        # optional time filter
        if max_time:
            if recipe.get("time") and recipe["time"] > max_time:
                continue

        sim = cosine_similarity(query_embedding, emb)
        similarities.append((i, sim))

    similarities.sort(key=lambda x: x[1], reverse=True)

    top_k = similarities[:3]

    results = []

    for idx, score in top_k:
        results.append({
            "recipe": chunks[idx],
            "similarity": float(score),
            "time": recipes[idx].get("time", 0)
        })

    return results


# ------------------------------------------------------------
# HEALTH CHECK
# ------------------------------------------------------------
@app.route("/")
def home():
    return jsonify({"message": "🍽️ Cooking API running"})


# ------------------------------------------------------------
# MAIN CHAT ENDPOINT (POST)
# ------------------------------------------------------------
@app.route("/search", methods=["POST"])
def search():

    try:
        data = request.get_json()

        query = data.get("query", "").lower()
        max_time = data.get("max_time", None)

        if not query:
            return jsonify({"error": "query is required"}), 400

        # STEP 1: Retrieve recipes
        results = search_recipes(query, max_time)

        recipe_texts = [r["recipe"] for r in results]

        # STEP 2: LLM response (Ollama)
        ai_response = llm.generate(query, recipe_texts)

        # STEP 3: Return to frontend
        return jsonify({
            "query": query,
            "results": results,
            "ai_response": ai_response
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


# ------------------------------------------------------------
# RUN SERVER
# ------------------------------------------------------------
if __name__ == "__main__":

    print("🚀 BACKEND running on:")
    print("http://127.0.0.1:5001")

    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True,
        use_reloader=False
    )