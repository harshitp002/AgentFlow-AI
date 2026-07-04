from app.graph.workflow import workflow
from app.graph.state import GraphState


def run_test(question: str):

    print("=" * 80)
    print(f"Question : {question}")
    print("=" * 80)

    state = GraphState(
        question=question,
    )

    result = workflow.invoke(state)

    print("\nFinal Answer\n")
    print(result.final_answer)


if __name__ == "__main__":

    run_test(
        "What is LangGraph?"
    )

    run_test(
        "Latest LangGraph updates"
    )

    run_test(
        "Compare LangChain and LangGraph with latest updates."
    )