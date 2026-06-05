import pandas as pd
import json
import re


# ------------------------------------------------------------
# 🧹 CLEAN TEXT
# ------------------------------------------------------------
def clean_text(text):

    if not text:
        return ""

    text = str(text).lower()

    text = re.sub(r"[^\w\s]", "", text)
    text = re.sub(r"\s+", " ", text).strip()

    return text


# ------------------------------------------------------------
# 🥗 PARSE LIST FIELD
# ------------------------------------------------------------
def parse_list_field(value):

    if isinstance(value, list):
        return [clean_text(v) for v in value]

    if isinstance(value, str):

        value = (
            value.replace("[", "")
            .replace("]", "")
            .replace('"', "")
            .replace("'", "")
        )

        return [
            clean_text(v.strip())
            for v in value.split(",")
            if v.strip()
        ]

    return []


# ------------------------------------------------------------
# ⏱️ EXTRACT / ESTIMATE TIME
# ------------------------------------------------------------
def estimate_time(directions, num_steps):

    # 🔥 try finding minutes inside directions text
    text = " ".join(directions)

    match = re.search(r"(\d+)\s*(minute|min)", text)

    if match:
        return int(match.group(1))

    # 🔥 fallback estimation
    if num_steps:
        return int(num_steps) * 5

    return 10


# ------------------------------------------------------------
# 📥 LOAD CSV
# ------------------------------------------------------------
def load_csv(path):
    return pd.read_csv(path)


# ------------------------------------------------------------
# 🧼 CLEAN DATA
# ------------------------------------------------------------
def clean_data(df):

    records = df.to_dict(orient="records")

    cleaned = []

    for r in records:

        directions = parse_list_field(
            r.get("directions", "")
        )

        num_steps = int(
            r.get("num_steps", 0)
        )

        recipe = {

            "title": clean_text(
                r.get("recipe_title", "")
            ),

            "category": clean_text(
                r.get("category", "")
            ),

            "subcategory": clean_text(
                r.get("subcategory", "")
            ),

            "description": clean_text(
                r.get("description", "")
            ),

            "ingredients": parse_list_field(
                r.get("ingredients", "")
            ),

            "directions": directions,

            "num_ingredients": int(
                r.get("num_ingredients", 0)
            ),

            "num_steps": num_steps,

            # 🔥 FIXED TIME
            "time": estimate_time(
                directions,
                num_steps
            )
        }

        cleaned.append(recipe)

    return cleaned


# ------------------------------------------------------------
# 💾 SAVE JSON
# ------------------------------------------------------------
def save_json(data, path):

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)
