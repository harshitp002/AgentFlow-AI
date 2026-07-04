from langchain_chroma import Chroma
from app.rag.embeddings import embeddings

VECTOR_DB = "vector_db"

def get_vector_store():
    return Chroma(
        persist_directory=VECTOR_DB,
        embedding_function=embeddings,
    )