from app.agents.reviewer import reviewer


def run_test(question: str, draft: str):
    print("=" * 60)
    print(f"Question : {question}")
    print("-" * 60)

    result = reviewer.review(
        question=question,
        draft=draft,
    )

    print(result)
    print()


if __name__ == "__main__":

    run_test(
        question="What is LangGraph?",
        draft="""
LangGraph is framework built on LangChain.
It help build stateful AI applications.
It have workflow.
""",
    )

    run_test(
        question="Compare LangChain and LangGraph.",
        draft="""
LangChain is framework for LLM.
LangGraph is built on top of LangChain.
LangGraph supports stateful workflows.
LangGraph supports stateful workflows.
""",
    )

    run_test(
        question="Latest LangGraph updates",
        draft="""
Latest version improved checkpointing.
Also improved performance.
""",
    )