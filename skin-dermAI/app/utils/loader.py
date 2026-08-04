from pathlib import Path
from bs4 import BeautifulSoup
import pandas as pd


# ==========================================
# Load a single HTML file
# ==========================================
def load_html_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    # Parse HTML
    soup = BeautifulSoup(html, "html.parser")

    # Extract visible text
    text = soup.get_text(separator=" ", strip=True)

    return text


# ==========================================
# Load all HTML files from a folder
# ==========================================
def load_html_folder(folder_path):
    documents = []

    folder = Path(folder_path)

    for file in folder.glob("*.html"):
        text = load_html_file(file)

        documents.append({
            "source": str(file),
            "text": text
        })

    return documents


# ==========================================
# Load CSV as DataFrame (for inspection)
# ==========================================
def load_csv_file(file_path):
    df = pd.read_csv(file_path)

    return df


# ==========================================
# Convert CSV rows into RAG documents
# ==========================================

def load_products_csv(file_path):
    df = pd.read_csv(file_path)

    # Remove ID column
    if "ID" in df.columns:
        df = df.drop(columns=["ID"])

    # Remove hair-related rows
    hair_keywords = [
        "hair",
        "hair loss",
        "dandruff",
        "scalp"
    ]

    df = df[
        ~df["Skin_or_Hair_Type"]
        .astype(str)
        .str.lower()
        .str.contains("|".join(hair_keywords), na=False)
    ]

    documents = []

    for _, row in df.iterrows():

        text = f"""
Category: {row['Category']}

Problem: {row['Problem']}

Skin Type: {row['Skin_or_Hair_Type']}

Symptoms: {row['Symptoms']}

Ingredients: {row['Ingredients']}

Preparation: {row['Preparation']}

Usage: {row['Usage']}

Frequency: {row['Frequency']}

Precautions: {row['Precautions']}
"""

        documents.append({
            "source": "products_dataset",
            "text": text
        })

    return documents

# ==========================================
# Testing
# ==========================================
if __name__ == "__main__":

    # Load HTML sources
    dermnet_docs = load_html_folder("data/raw/dermnet")
    mayo_docs = load_html_folder("data/raw/mayo")
    ingredient_docs = load_html_folder("data/raw/ingredients")

    # Combine all HTML documents
    all_docs = dermnet_docs + mayo_docs + ingredient_docs

    print(f"Total HTML documents loaded: {len(all_docs)}")

    print("\nFirst HTML document:")
    print(all_docs[0]["source"])
    print(all_docs[0]["text"][:500])

    # Load CSV as DataFrame
    products_df = load_csv_file("data/raw/products/dataset.csv")

    print("\nProducts Dataset Preview:")
    print(products_df.head())

    print("\nColumns:")
    print(products_df.columns.tolist())

    # Convert CSV rows into documents
    product_docs = load_products_csv(
        "data/raw/products/dataset.csv"
    )

    print(f"\nProduct documents loaded: {len(product_docs)}")

    print("\nFirst Product Document:")
    print(product_docs[0]["text"])