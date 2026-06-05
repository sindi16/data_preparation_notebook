import json
import numpy as np

from app.config import (
    CHUNKS_PATH,
    FAISS_INDEX_PATH,
    MODEL_NAME,
)

from app.services.embedder import Embedder
from app.services.llm import OllamaLLM


# ------------------------------------------------------------
# 🚀 MAIN
# ------------------------------------------------------------
def main():

    print("Loading chunks...")

    with open(
        CHUNKS_PATH,
        "r",
        encoding="utf-8"
    ) as f:

        chunks = json.load(f)

    print("Loading recipes...")

    with open(
        "data/processed/recipes_clean.json",
        "r",
        encoding="utf-8"
    ) as f:

        recipes = json.load(f)

    print("Loading FAISS index...")

    embedder = Embedder(MODEL_NAME)

    index = embedder.load_faiss_index(
        FAISS_INDEX_PATH
    )

    # --------------------------------------------------------
    # 🔍 USER QUERY
    # --------------------------------------------------------
    query = input(
        "\n🍽️ Ask something about cooking: "
    ).lower()

    max_time_input = input(
        "⏱️ Max cooking time (optional): "
    )

    max_time = (
        int(max_time_input)
        if max_time_input
        else None
    )

    # --------------------------------------------------------
    # 🔹 QUERY → EMBEDDING
    # --------------------------------------------------------
    query_embedding = embedder.encode(
        [query]
    )[0]

    # --------------------------------------------------------
    # 🔥 FAISS SEARCH
    # --------------------------------------------------------
    distances, indices = index.search(
        np.array([query_embedding]),
        20
    )

    top_indices = indices[0]

    print("\n🍽️ RESULTS:\n")

    retrieved_recipes = []

    seen = set()

    rank = 1

    # --------------------------------------------------------
    # 🔍 LOOP RESULTS
    # --------------------------------------------------------
    for i, idx in enumerate(top_indices):

        recipe_text = chunks[idx]

        recipe = recipes[idx]

        # ❌ REMOVE DUPLICATES
        if recipe_text in seen:
            continue

        seen.add(recipe_text)

        # ⏱️ TIME FILTER
        if max_time:

            if recipe["time"] > max_time:
                continue

        # 🔹 DISTANCE → SCORE
        score = 1 / (
            1 + distances[0][i]
        )

        # ❌ SKIP WEAK RESULTS
        if score < 0.45:
            continue

        # 🔹 LABELS
        if score >= 0.65:
            label = "⭐ Strong match"

        elif score >= 0.55:
            label = "👍 Good match"

        else:
            label = "⚠️ Weak match"

        # ----------------------------------------------------
        # 🖨️ PRINT RESULT
        # ----------------------------------------------------
        print(f"🍝 Result #{rank} — {label}")

        print(
            f"📊 Similarity: {round(score, 3)}"
        )

        print(
            f"⏱️ Time: {recipe['time']} min"
        )

        print(
            f"📄 Recipe:\n{recipe_text}"
        )

        print("-" * 60)

        # save for Gemini
        retrieved_recipes.append(
            recipe_text
        )

        rank += 1

        # 🔹 ONLY TOP 3
        if rank > 3:
            break

    # --------------------------------------------------------
    # 🤖 GEMINI RESPONSE
    # --------------------------------------------------------
    print("\n🤖 AI CHEF RESPONSE:\n")

    llm = OllamaLLM("phi3")

    answer = llm.generate(
        query,
        retrieved_recipes
    )

    print(answer)


# ------------------------------------------------------------
# ▶️ RUN
# ------------------------------------------------------------
if __name__ == "__main__":
    main()
