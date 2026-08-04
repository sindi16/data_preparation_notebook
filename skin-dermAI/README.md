# DERMAI - AI Skincare Assistant

DERMAI is an AI-powered skincare assistant that provides personalized skincare guidance using **Retrieval-Augmented Generation (RAG)**.

The system combines a skincare knowledge base, semantic search, embeddings, FAISS vector database, and an LLM to generate more reliable skincare recommendations based on retrieved information.

---

# Project Overview

Many skincare chatbots generate answers directly from an LLM, which can lead to inaccurate information or hallucinations.

DERMAI uses a **RAG pipeline** where the AI first retrieves relevant skincare information from a curated knowledge base and then generates an answer using that retrieved context.

The goal is to create a skincare assistant that provides:

- Personalized skincare advice
- Ingredient explanations
- Skin concern guidance
- AM/PM routine recommendations
- Safer AI responses using retrieved knowledge

---

# Features

## AI Skincare Chatbot

Users can ask questions such as:

```
I have oily skin and dark spots, what routine should I use?

What ingredients help hyperpigmentation?

Can retinol help wrinkles?

Can I use niacinamide with vitamin C?
```

The chatbot retrieves relevant skincare information and generates an answer.

---

## Skin Scan Interface

Users can upload or capture a skin image through the interface.

The system provides skin concern insights and allows users to request a personalized routine.

---

## User Profile

Users can:

- Create an account
- Save skincare routines
- Store preferences
- Access previous recommendations

---

# System Architecture

```
                 User Question
                       |
                       ↓

              Frontend Chat Interface

                       |
                       ↓

                 Flask API

                       |
                       ↓

              RAG Pipeline

        ┌──────────────┴──────────────┐
        ↓                             ↓

 Question Embedding              Knowledge Base

        ↓                             ↓

 Sentence Transformer             Skincare Documents

        ↓                             ↓

        └──────────────┬──────────────┘

                       ↓

              FAISS Similarity Search

                       ↓

             Relevant Context Chunks

                       ↓

                    LLM

                       ↓

             Generated AI Response
```

---

# Data Collection

The knowledge base was created from multiple skincare sources.

## Sources

### DermNet

Used for:

- Skin diseases
- Skin conditions
- Symptoms
- General skincare information

Example:

```
DermNet HTML files
        ↓
BeautifulSoup
        ↓
Extracted text
```

---

### Mayo Clinic

Used for:

- Medical skincare information
- Conditions
- General recommendations

---

### Incidecoder

Used for:

- Ingredient knowledge
- Ingredient benefits
- Ingredient compatibility

Examples:

- Niacinamide
- Vitamin C
- Retinol
- Hyaluronic Acid
- Salicylic Acid

---

### Organic NaturalCare Dataset

Used for:

- Product information
- Skincare product knowledge

---

# Data Processing Pipeline

Raw data:

```
HTML files
CSV files
        |
        ↓

Text Extraction

        |
        ↓

Cleaning

        |
        ↓

Chunking

        |
        ↓

Embeddings

        |
        ↓

FAISS Vector Database
```

---

# Document Loading

HTML documents are processed using BeautifulSoup.

Example:

```
HTML webpage

      ↓

Remove HTML tags

      ↓

Extract clean text
```

Libraries:

- BeautifulSoup
- pathlib

---

# Text Chunking

Large documents are divided into smaller chunks.

Before:

```
Acne Article
-----------------
Entire document
-----------------
```

After:

```
Chunk 1:
What is acne?

Chunk 2:
Causes of acne

Chunk 3:
Treatment options

Chunk 4:
Prevention
```

Benefits:

- Better retrieval accuracy
- More relevant context
- Faster similarity search

Configuration:

```
chunk_size = 500
chunk_overlap = 100
```

The final knowledge base contains:

```
706 skincare chunks
```

---

# Embeddings

Text cannot be directly searched by AI models.

The system converts text into numerical vectors.

Example:

```
"I have oily skin"

        ↓

Embedding Model

        ↓

[0.231, -0.521, 0.872....]
```

These vectors represent the meaning of the text.

---

# Sentence Transformer

Model used:

```
sentence-transformers/all-MiniLM-L6-v2
```

Why MiniLM?

- Lightweight
- Fast inference
- Good semantic understanding
- Suitable for local applications

---

# FAISS Vector Database

FAISS is used for similarity search.

Process:

```
706 text chunks

        ↓

Embedding Model

        ↓

706 vectors

        ↓

FAISS Index

        ↓

Similarity Search
```

When a user asks a question:

```
User Question

        ↓

Question Embedding

        ↓

FAISS Search

        ↓

Top Similar Chunks

        ↓

LLM Context
```

---

# RAG Pipeline

The Retrieval-Augmented Generation pipeline:

## Step 1 - Retrieval

The system searches the vector database.

Example:

Question:

```
I have oily skin
```

Retrieves:

```
Oily skin information
Ingredients
Recommended routines
Precautions
```

---

## Step 2 - Context Creation

Retrieved documents are combined into context.

Example:

```
CONTEXT:

Oily skin produces excess sebum...
Niacinamide can help regulate oil...
```

---

## Step 3 - Generation

The LLM receives:

```
Context + User Question
```

and generates the final response.

---

# LLM Integration

The project uses a local LLM through Ollama.

Responsibilities:

- Understand user question
- Follow prompt instructions
- Generate final response
- Avoid unsupported answers

The prompt includes rules:

- Use retrieved context
- Avoid hallucination
- Provide safe skincare information
- Recommend professional help when needed

---

# Backend API

Backend:

```
Flask
```

Main endpoint:

```
POST /chat
```

Example request:

```json
{
 "q": "I have oily skin and dark spots"
}
```

Response:

```json
{
 "answer":
 "A routine with gentle cleansing..."
}
```

---

# Conversation Memory

Initially:

```
User question

      ↓

AI answer

      ↓

Conversation lost
```

After implementation:

```
User question

      ↓

AI answer

      ↓

Saved in chat memory
```

This allows future personalization.

---

# Frontend

Built with:

- HTML
- CSS
- JavaScript

Includes:

- Modern skincare interface
- Chatbot popup
- User authentication
- Skin scan interface
- Saved routines
- Theme switching

---

# Technologies Used

## Machine Learning

- Python
- Sentence Transformers
- FAISS
- NLP embeddings
- RAG architecture

## Backend

- Flask
- REST API
- Ollama

## Frontend

- HTML
- CSS
- JavaScript

## Data Processing

- Pandas
- BeautifulSoup
- LangChain text splitters

---

# Project Structure

```
DERMAI

├── app
│   ├── services
│   │   ├── embedder.py
│   │   ├── retriever.py
│   │   ├── vector_store.py
│   │   ├── rag_pipeline.py
│   │   └── llm.py
│   │
│   └── app.py
│
├── data
│   ├── raw
│   ├── cleaned
│   └── chunks
│
├── vector_store
│
├── frontend
│   ├── templates
│   └── static
│
├── scripts
│
├── requirements.txt
└── README.md
```

---

# Example Results

Example questions:

```
I have oily skin and dark spots, what routine should I use?
```

The system:

1. Creates question embedding
2. Retrieves relevant skincare chunks
3. Builds context
4. Sends context to LLM
5. Generates personalized response


---

# Future Improvements

Possible improvements:

- Better skin image analysis model
- Larger skincare dataset
- User preference learning
- Cloud deployment
- Better medical validation

---

# Author

Machine Learning Project

Built as an end-to-end AI application combining:

- NLP
- Retrieval-Augmented Generation
- Vector Search
- LLMs
- Web Development
