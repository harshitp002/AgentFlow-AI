from app.rag.vector_store import get_vector_store

print("=" * 50)
print("Testing Vector Store")
print("=" * 50)

db = get_vector_store()

print("✅ Chroma initialized successfully")
print("Type:", type(db))