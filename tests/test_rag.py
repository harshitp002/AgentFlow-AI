from app.rag.rag_chain import ask


def test_rag_basic():
    print("\n==================================================")
    print("Testing RAG Pipeline")
    print("==================================================")

    query = "What is this document about?"

    print(f"\nQuery: {query}\n")

    answer = ask(query)

    print("\n--- LLM Answer ---\n")
    print(answer)

    assert answer is not None, "RAG returned None"
    assert len(answer) > 0, "Empty response from RAG"

    print("\n✅ RAG test passed!")


if __name__ == "__main__":
    test_rag_basic()