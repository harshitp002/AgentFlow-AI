from app.graph.state import GraphState


def router(state: GraphState) -> str:
    """
    Decide which node should execute next
    based on Planner output.
    """

    tasks = set(state.tasks)

    if tasks == {"rag"}:
        return "rag"

    if tasks == {"search"}:
        return "search"

    if tasks == {"rag", "search"}:
        return "both"

    return "generator"