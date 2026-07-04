from app.rag.loader import load_documents
from app.rag.splitter import split_documents

print("=" * 50)
print("Testing Text Splitter")
print("=" * 50)

# Load PDF pages
documents = load_documents()

print(f"Pages Loaded : {len(documents)}")

# Split into chunks
chunks = split_documents(documents)

print(f"Chunks Created : {len(chunks)}")

print("\n" + "=" * 50)
print("First 3 Chunks")
print("=" * 50)

for i, chunk in enumerate(chunks[:3], start=1):
    print(f"\nChunk {i}")
    print("-" * 40)
    print("Characters:", len(chunk.page_content))
    print("Metadata:", chunk.metadata)
    print("\nPreview:")
    print(chunk.page_content[:300])