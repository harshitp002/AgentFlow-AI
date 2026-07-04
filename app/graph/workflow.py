from langgraph.graph import StateGraph, START, END

from app.graph.state import GraphState
from app.graph.router import router

from app.graph.nodes import (
    planner_node,
    rag_node,
    search_node,
    generator_node,
    reviewer_node,
)


graph = StateGraph(GraphState)

# ----------------------------
# Register Nodes
# ----------------------------

graph.add_node(
    "planner",
    planner_node,
)

graph.add_node(
    "rag",
    rag_node,
)

graph.add_node(
    "search",
    search_node,
)

graph.add_node(
    "generator",
    generator_node,
)

graph.add_node(
    "reviewer",
    reviewer_node,
)

# ----------------------------
# Start
# ----------------------------

graph.add_edge(
    START,
    "planner",
)

# ----------------------------
# Conditional Routing
# ----------------------------

graph.add_conditional_edges(
    "planner",
    router,
    {
        "rag": "rag",
        "search": "search",
        "both": "rag",
        "generator": "generator",
    },
)

# ----------------------------
# Remaining Flow
# ----------------------------

graph.add_edge(
    "rag",
    "generator",
)

graph.add_edge(
    "search",
    "generator",
)

graph.add_edge(
    "generator",
    "reviewer",
)

graph.add_edge(
    "reviewer",
    END,
)

# ----------------------------
# Compile
# ----------------------------

workflow = graph.compile()