from langchain_core.documents import Document

from app.rag.vector_store import get_vector_store

print("=" * 50)
print("Testing Vector Insert")
print("=" * 50)

db = get_vector_store()

doc = Document(
    page_content="LangGraph is a framework for building AI agents.",
    metadata={"source": "test"}
)

db.add_documents([doc])

print("✅ Document inserted successfully!")

results = db.similarity_search("What is LangGraph?", k=1)

# print("\nRetrieved Document:")
# print(results[0].page_content)

print("\n" + "=" * 50)
print("Retrieved Results")
print("=" * 50)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("Content :", doc.page_content)
    print("Metadata:", doc.metadata)