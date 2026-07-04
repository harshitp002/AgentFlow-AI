from app.rag.retriever import retrieve


def rag_tool(query):

    docs = retrieve(query)

    return "\n".join(

        doc.page_content

        for doc in docs

    )