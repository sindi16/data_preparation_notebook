from app.utils.loader import clean_text


# ------------------------------------------------------------
# ✂️ BUILD CHUNK
# ------------------------------------------------------------
def build_chunk(recipe):

    title = recipe.get("title", "")

    ingredients = recipe.get("ingredients", [])

    directions = recipe.get("directions", [])

    description = recipe.get("description", "")

    ingredients_text = " ".join(ingredients)

    directions_text = " ".join(directions)

    chunk = f"""
    {title}
    {description}
    Ingredients: {ingredients_text}
    Directions: {directions_text}
    """

    return clean_text(chunk)


# ------------------------------------------------------------
# 📦 CREATE CHUNKS
# ------------------------------------------------------------
def create_chunks(recipes):

    chunks = []

    for recipe in recipes:
        chunks.append(build_chunk(recipe))

    return chunks
