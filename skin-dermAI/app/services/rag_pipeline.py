from app.services.retriever import retrieve
from app.services.llm import generate_answer


def run_rag(question, top_k=3):

    chunks = retrieve(question, top_k=top_k)

    answer = generate_answer(question, chunks)

    return {
        "question": question,
        "answer": answer,
        "chunks": chunks
    }