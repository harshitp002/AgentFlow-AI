import time
from app.rag.loader import load_documents
from app.rag.splitter import split_documents
from app.rag.vector_store import get_vector_store


def ingest():
    print("Loading documents...")
    docs = load_documents()
    print(f"Loaded {len(docs)} pages")

    print("Splitting...")
    chunks = split_documents(docs)

    print(f"Created {len(chunks)} chunks")

    print("Connecting to Chroma...")
    db = get_vector_store()

    print("Generating embeddings and indexing...")

    BATCH_SIZE = 5

    # db.add_documents(chunks)


    for i in range(0, len(chunks), BATCH_SIZE):
        batch = chunks[i:i + BATCH_SIZE]

        db.add_documents(batch)

        print(f"Indexed batch {i//BATCH_SIZE + 1} ({len(batch)} chunks)")

        time.sleep(6)
        
    print(f"✅ Indexed {len(chunks)} chunks")


if __name__ == "__main__":

    ingest()