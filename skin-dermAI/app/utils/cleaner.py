import re
from app.utils.loader import (
    load_html_folder,
    load_products_csv
)

# Clean one text document
def clean_text(text):

    text = text.lower()

    noise_words = [
        "ctrl k",
        "search",
        "menu",
        "give feedback",
        "skin checker",
        "dermnet does not provide",
        "important notice",
        "home topics",
        "quick links"
    ]

    for word in noise_words:
        text = text.replace(word, "")

    import re
    text = re.sub(r"\s+", " ", text)

    return text.strip()

# Clean a list of documents
def clean_documents(documents):

    cleaned_docs = []

    for doc in documents:

        cleaned_text = clean_text(doc["text"])

        cleaned_docs.append({
            "source": doc["source"],
            "text": cleaned_text
        })

    return cleaned_docs


if __name__ == "__main__":

    # HTML sources
    dermnet_docs = load_html_folder("data/raw/dermnet")
    mayo_docs = load_html_folder("data/raw/mayo")
    ingredient_docs = load_html_folder("data/raw/ingredients")

    # CSV source
    product_docs = load_products_csv(
        "data/raw/products/dataset.csv"
    )

    # Merge all documents
    all_docs = (
        dermnet_docs
        + mayo_docs
        + ingredient_docs
        + product_docs
    )

    # Clean all documents
    cleaned_docs = clean_documents(all_docs)

    print(f"Total cleaned documents: {len(cleaned_docs)}")

    print("\nFirst cleaned document:\n")
    print(cleaned_docs[0]["text"][:1000])