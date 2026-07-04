from app.agents.search import search_agent


def run_test(question: str):
    print("=" * 60)
    print(f"Question : {question}")
    print("-" * 60)

    answer = search_agent.search_web(question)

    print(answer)
    print()


if __name__ == "__main__":
    run_test("What are the latest LangGraph features?")

    run_test("Latest AI news today")

    run_test("Who won the most recent Wimbledon men's singles title?")