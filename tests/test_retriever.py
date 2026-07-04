from app.rag.retriever import retrieve


def test_retriever_basic():
    print("\n==================================================")
    print("Testing Retriever")
    print("==================================================")

    query = "What is this document about?"

    print(f"\nQuery: {query}\n")

    docs = retrieve(query)

    print(f"Retrieved {len(docs)} documents\n")

    assert docs is not None, "Retriever returned None"
    assert len(docs) > 0, "No documents retrieved"

    for i, doc in enumerate(docs):
        print(f"\n--- Chunk {i+1} ---")
        print(doc.page_content[:400])
        print("\nMetadata:", doc.metadata)

    print("\n✅ Retriever test passed!")


if __name__ == "__main__":
    test_retriever_basic()