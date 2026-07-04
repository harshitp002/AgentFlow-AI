from app.rag.retriever import retrieve


def retriever(state):

    docs = retrieve(state["question"])

    context = "\n\n".join(

        d.page_content

        for d in docs
    )

    return {

        "context": context

    }