from app.graph.state import GraphState

from app.agents.planner import planner
from app.agents.search import search_agent
from app.agents.generator import generator
from app.agents.reviewer import reviewer

# Change this import according to your RAG implementation
from app.rag.retriever import retrieve_context


def planner_node(state: GraphState) -> GraphState:
    """
    Runs the Planner Agent and updates the graph state.
    """

    plan = planner.plan(state.question)

    state.tasks = plan.tasks
    state.reason = plan.reason

    return state


def rag_node(state: GraphState) -> GraphState:
    """
    Retrieves relevant document context.
    """

    state.rag_result = retrieve_context(state.question)

    return state


def search_node(state: GraphState) -> GraphState:
    """
    Retrieves recent information from the web.
    """

    state.search_result = search_agent.search_web(
        state.question
    )

    return state


def generator_node(state: GraphState) -> GraphState:
    """
    Generates the first draft answer.
    """

    state.draft = generator.generate(
        question=state.question,
        rag_result=state.rag_result,
        search_result=state.search_result,
    )

    return state


def reviewer_node(state: GraphState) -> GraphState:
    """
    Reviews and improves the generated answer.
    """

    state.final_answer = reviewer.review(
        question=state.question,
        answer=state.draft,
    )

    return state