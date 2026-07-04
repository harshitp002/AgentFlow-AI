from app.agents.generator import generator


def run_test(question, rag_result="", search_result=""):
    print("=" * 60)
    print(f"Question : {question}")
    print("-" * 60)

    answer = generator.generate(
        question=question,
        rag_result=rag_result,
        search_result=search_result,
    )

    print(answer)
    print()


if __name__ == "__main__":

    run_test(
        question="What is LangGraph?",
        rag_result="""
LangGraph is a framework built on top of LangChain for creating
stateful, multi-agent AI applications.
""",
    )

    run_test(
        question="Latest LangGraph updates",
        search_result="""
LangGraph 1.2 introduced improvements in workflow execution,
checkpointing, and multi-agent orchestration.
""",
    )

    run_test(
        question="Compare LangChain and LangGraph with latest updates.",
        rag_result="""
LangChain provides components for LLM applications.
LangGraph enables stateful workflows.
""",
        search_result="""
The latest LangGraph release improves durability and performance.
""",
    )