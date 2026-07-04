from app.rag.loader import load_documents

print("=" * 50)
print("Testing PDF Loader")
print("=" * 50)

documents = load_documents()

print(f"✅ Loaded {len(documents)} pages")

print("\nFirst 3 pages:\n")

for i, doc in enumerate(documents[:3], start=1):
    print("=" * 50)
    print(f"Page {i}")
    print("=" * 50)
    print("Metadata:", doc.metadata)
    print("\nContent Preview:")
    print(doc.page_content[:300])