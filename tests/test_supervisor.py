from app.agents.supervisor import supervisor


def run_test(question: str):
    print("=" * 80)
    print(f"Question : {question}")
    print("=" * 80)

    answer = supervisor.run(question)

    print("\n")
    print("=" * 80)
    print("FINAL ANSWER")
    print("=" * 80)
    print(answer)
    print()


if __name__ == "__main__":

    run_test("What is LangGraph?")

    run_test("What are the latest LangGraph features?")

    run_test("Compare LangChain and LangGraph with latest updates.")