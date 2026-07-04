from app.rag.embeddings import embeddings

print("Testing Google Embeddings...")

vector = embeddings.embed_query("What is LangGraph?")

print("Embedding generated successfully!")
print(f"Type: {type(vector)}")
print(f"Length: {len(vector)}")
print(f"First 5 values: {vector[:5]}")