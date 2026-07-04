from app.rag.vector_store import get_vector_store

db = get_vector_store()

retriever = db.as_retriever(
    search_kwargs={
        "k":4
    }
)

def retrieve(query):
    return retriever.invoke(query)
    

def retrieve_context(query: str) -> str:
    """
    Retrieve relevant documents and convert them into
    a single context string for the Generator Agent.
    """

    docs = retrieve(query)

    if not docs:
        return ""

    context = "\n\n---\n\n".join(
        doc.page_content.strip()
        for doc in docs
    )

    # Prevent overly large prompts
    MAX_CONTEXT_CHARS = 12000

    return context[:MAX_CONTEXT_CHARS]