pandas → read CSV (recipes.csv)
numpy → store embeddings (.npy)
scikit-learn → cosine similarity (search)
sentence-transformers → convert text → embeddings (AI brain)
LOAD → CLEAN → CHUNK → EMBED → SEARCH (index)

⚙️ app/config.py

👉 central settings

file paths
model name
app/utils/loader.py

👉 load + clean data

read CSV
fix ingredients
normalize text

app/utils/chunker.py

👉 split recipes into small text

combine title + ingredients + instructions
create chunks

🧠 app/services/embedder.py

👉 convert text → embeddings

uses sentence-transformers

scripts/ingest.py

👉 MAIN PIPELINE (calls everything)

loader → chunker → embedder → save results

scripts/test_pipeline.py

👉 test search

input query
find best recipe

User question
   ↓
Convert question → embedding (Transformer encoder)
   ↓
Find most similar recipe
   ↓
Return stored text (recipe)


What it CANNOT do

Your system does NOT:

❌ generate new sentences creatively
❌ invent new recipes
❌ write explanations word-by-word
❌ continue conversation naturally


What your system REALLY does

Your chatbot is:

👉 a semantic search engine over recipes

So it:

✔ understands the user’s meaning
✔ compares it with your recipe database
✔ returns the closest matching recipes(semantic similarity)


🧠 1. What you have now

👉 Semantic search system

finds closest recipes
returns stored text
no creativity
🚀 2. What you want to add

You want:

❌ generate new sentences
❌ explain recipes
❌ talk naturally
❌ continue conversation

👉 This requires a Large Language Model (LLM)

Examples:

GPT-4
LLaMA
Mistral

What your chunker.py does (simple idea)

👉 It converts each recipe into one clean sentence (text block)

Why?

Because your embedding model (MiniLM) needs plain text, not structured data.


Now you connect everything:

👉 scripts/ingest.py

This will:

call loader
call chunker
call embedder
save everything


What ingest.py does

👉 Runs your FULL pipeline:

CSV → clean → chunks → embeddings → save

👉 After this runs, your chatbot has its AI memory ready

User question
   ↓
Convert → embedding
   ↓
Compare with stored embeddings
   ↓
Find most similar recipe
   ↓
Print result
User question → embedding → compare → best match → print result


Why this is needed

👉 __init__.py tells Python:

“This folder is a module/package”

Without it → Python cannot import app.config

DATASET (CSV)
   ↓
loader.py
   ↓
clean structured recipes (JSON)
   ↓
chunker.py
   ↓
text chunks (1 recipe = 1 text block)
   ↓
embedder.py (MiniLM Transformer)
   ↓
embeddings.npy (AI memory database)
   ↓
test_pipeline.py
   ↓
USER QUERY → semantic search → result
python -m scripts.ingest

Similarity: 0.53”?

This is cosine similarity score

Range:

1.0 → identical meaning
0.0 → unrelated


ingest.py (BUILD PHASE)

👉 You run this ONLY when data changes

It does:
load dataset
clean data
create chunks
generate embeddings
save .json + .npy files



👉 Your system is a recipe chatbot + semantic search engine

So the user:

✔ asks questions
✔ searches recipes
✔ gets recommendations

Example:

“chicken pasta”
“something with tomatoes”
“easy breakfast ideas”

👉 And the system returns best matching recipes from dataset
👉 Your system is a recipe chatbot + semantic search engine

So the user:

✔ asks questions
✔ searches recipes
✔ gets recommendations

Example:

“chicken pasta”
“something with tomatoes”
“easy breakfast ideas”

👉 And the system returns best matching recipes from dataset

This is a READ-ONLY AI system


Simple recipe search

User:

chicken pasta

✔ returns recipes with chicken + pasta

🟢 2. Ingredients-based search

User:

chicken tomato garlic

✔ finds recipes using those ingredients
✔ already works perfectly

🟢 3. “Type of meal”

User:

breakfast ideas
healthy dinner
quick snack

✔ embedding understands meaning
✔ returns relevant recipes

🟢 4. Time-based (ONLY if you added filter)

User sends:

{
  "query": "quick meal",
  "max_time": 20
}

✔ filters + search
✔ works if time exists

🟢 5. Combined queries (BEST USE)
{
  "query": "chicken tomato",
  "max_time": 30
}

✔ THIS is your strongest feature


- WITH ingredient filter (your new system)

Now it does:

STEP 1 — check ingredients first

Only keeps recipes that contain:

chicken OR tomato OR garlic
STEP 2 — THEN semantic search

From those filtered recipes only:

ranks best match
returns top 3
🧠 IN SIMPLE WORDS

👉 Before:

"find similar recipes"

# 🍳 Cooking Chatbot — System Architecture Summary

## 🧠 Overview

This project is a **semantic recipe search system** using NLP embeddings.

It allows users to search recipes by meaning instead of keywords.

Example:
- "I want creamy pasta"
- "spicy chicken dinner"

👉 The system understands intent and returns the most relevant recipe.



What you built:
embeddings stored in .npy
loop through all vectors
compute cosine similarity
sort top results
User query
   ↓
Convert to embedding (vector)
   ↓
Compare with dataset embeddings
   ↓
Compute similarity (cosine or distance)
   ↓
Find closest vectors in space
   ↓
Return Top 3 recipes

Convert my entire system from numpy to FAISS step by step


Because now your missing part is:

natural answers
conversational chatbot behavior
---

# 📁 File Connection Map (Simplified)

---

## ⚙️ `config.py` — CONTROL CENTER

### Purpose:
Central configuration file used by all modules.

### Stores:
- dataset path  
- model name  
- output file paths  

### Behavior:
✔ no processing  
✔ only configuration  

---

## 📥 `loader.py` — DATA PREPARATION

### Purpose:
Loads and cleans raw recipe dataset.

### Does:
- reads CSV dataset  
- cleans text (lowercase, remove noise)  
- formats ingredients  

### Output:
```python
[
  {
    "title": "...",
    "ingredients": [...],
    "instructions": "..."
  }
]
# ✂️ chunker.py — TEXT BUILDER

## 🧠 Purpose:
Converts structured recipes into AI-readable text.

## ⚙️ Does:
- merges title + ingredients + instructions  
- creates ONE text per recipe  

## 📤 Output:
```text
[
  "recipe text 1",
  "recipe text 2",
  ...
]

# 🧠 embedder.py — AI BRAIN

## 🧠 Purpose:
Converts text into numerical vectors (embeddings).

## 🤖 Model used:
:contentReference[oaicite:0]{index=0}  

## ⚙️ Does:
- converts text → embeddings  
- stores embeddings as `.npy` file  

## 📤 Output:
```text
[
  [0.12, -0.44, ...],
  [0.98, 0.22, ...]
]

# 🚀 ingest.py — PIPELINE CONTROLLER

## 🧠 Purpose:
Runs the full data preprocessing pipeline and builds the AI database.

## 🔄 Workflow:
- Load dataset (`loader.py`)
- Clean raw data
- Create text chunks (`chunker.py`)
- Generate embeddings (`embedder.py`)

## 📦 Output files:
- `recipes_clean.json`
- `chunks.json`
- `embeddings.npy`

👉 This step builds your **AI memory database**

---| Without LLM         | With LLM                     |
| ------------------- | ---------------------------- |
| Search engine       | Intelligent assistant        |
| Retrieves text      | Generates answers            |
| No reasoning        | Reasoning                    |
| No summarization    | Summarization                |
| Static output       | Conversational               |
| Similarity only     | Context understanding        |
| Raw recipes         | Personalized response        |
| Cannot explain      | Can explain                  |
| Cannot combine docs | Can combine multiple recipes |




Where transformations happen (important understanding)
1. INGEST (run once or when data changes)

📍 scripts/ingest.py

Does:

load dataset
clean data
create chunks
create embeddings
build FAISS index (if you added it)

👉 You ONLY rerun this if:

you add new recipes
you change preprocessing
2. RETRIEVAL (test_pipeline / API)

📍 scripts/test_pipeline.py

Does:

user query → embedding
FAISS search
top k results
send to LLM (Gemini)

👉 This runs EVERY user query

3. LLM layer (new step)

📍 app/services/llm.py

Does:

takes query + retrieved recipes
generates final answer

# 🧪 test_pipeline.py — SEARCH ENGINE (CHATBOT CORE)

## 🧠 Purpose:
Implements semantic search to find relevant recipes based on user input.

## 🔄 Workflow:
- User enters a question
- Convert question → embedding
- Compare with stored embeddings
- Find most similar recipe
- Return best match

👉 This is the **chatbot interaction layer**

---
query embedding
↓
loop over all embeddings
↓
manual cosine similarity
↓
sort results

query embedding
↓
FAISS index.search()
↓
top k nearest vectors

First run:

python -m scripts.ingest

Because now you must:

recreate embeddings as float32
create the faiss.index file


User query
→ embedding
→ FAISS retrieves recipes
→ LLM reads retrieved recipes
→ LLM writes final answer


Flask API
    ↓
User query
    ↓
Embedding model
    ↓
FAISS retrieval
    ↓
Top recipes
    ↓
LLM prompt
    ↓
Mistral / Llama
    ↓
Final chatbot answer