from app.agents.planner import planner


def run_test(question: str):
    print("=" * 60)
    print(f"Question : {question}")
    print("-" * 60)

    result = planner.plan(question)

    print("Tasks  :", result.tasks)
    print("Reason :", result.reason)
    print()


if __name__ == "__main__":

    run_test(
        "What is LangGraph?"
    )

    run_test(
        "What are the latest LangGraph features released this month?"
    )

    run_test(
        "Compare LangChain and LangGraph with the latest updates."
    )