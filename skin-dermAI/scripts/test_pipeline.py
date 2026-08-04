from app.services.retriever import retrieve
from app.services.llm import generate_answer


def main():

    print("=" * 50)
    print("DERMAI FULL RAG TEST")
    print("=" * 50)

    while True:

        query = input("\nAsk a skincare question (or exit): ")

        if query.lower() == "exit":
            break

        # Step 1: retrieve chunks
        chunks = retrieve(query, top_k=3)

        # NEW: stop if nothing relevant found
        if not chunks:
            print("\nNo relevant skincare information found.")
            print("\n" + "=" * 50)
            continue

        print("\n--- RETRIEVED CHUNKS ---\n")

        for i, c in enumerate(chunks, 1):
            print(f"{i}. {c['text'][:300]}\n")

        # Step 2: LLM answer
        answer = generate_answer(query, chunks)

        print("\n--- FINAL ANSWER ---\n")
        print(answer)

        print("\n" + "=" * 50)


if __name__ == "__main__":
    main()