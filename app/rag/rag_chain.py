from app.llm import llm
from app.rag.retriever import retrieve


def ask(query: str) -> str:
    """
    Runs the Retrieval-Augmented Generation (RAG) pipeline.

    Flow:
    1. Retrieve relevant document chunks.
    2. Build context.
    3. Send context and question to the LLM.
    4. Return a grounded answer.
    """

    # Retrieve relevant chunks
    docs = retrieve(query)

    # Guardrail: No matching documents
    if not docs:
        return "I could not find relevant information in the documents."

    # Build context
    context = "\n\n---\n\n".join(
        doc.page_content.strip()
        for doc in docs
    )

    # Prevent overly large prompts
    MAX_CONTEXT_CHARS = 12000
    context = context[:MAX_CONTEXT_CHARS]

    # Prompt
    prompt = f"""
You are an expert AI assistant that answers questions using retrieved documents.

Instructions:
1. Answer ONLY using the provided context.
2. Never use outside knowledge.
3. Never invent or assume information.
4. If the answer is not present in the context, reply exactly:
"I don't know based on the provided documents."
5. If multiple documents contain useful information, combine them.
6. Keep the answer concise and accurate.

Context:
{context}

Question:
{query}

Answer:
"""

    try:
        response = llm.invoke(prompt)
        return response.content.strip()

    except Exception as e:
        return f"RAG Error: {e}"



# from app.rag.retriever import retrieve


# def get_context(query: str) -> str:
#     """
#     Retrieve relevant document chunks and build a context string.
#     """

#     docs = retrieve(query)

#     if not docs:
#         return ""

#     context = "\n\n---\n\n".join(
#         doc.page_content.strip()
#         for doc in docs
#     )

#     return context[:12000]