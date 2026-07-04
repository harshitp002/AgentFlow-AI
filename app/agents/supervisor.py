from app.agents.planner import planner
from app.agents.search import search_agent
from app.agents.generator import generator
from app.agents.reviewer import reviewer

from app.rag.rag_chain import get_context


class SupervisorAgent:
    """
    Supervisor Agent responsible for orchestrating
    all other agents.
    """

    def run(self, question: str) -> str:
        """
        Execute the complete Agentic RAG workflow.
        """

        plan = planner.plan(question)

        rag_result = ""
        search_result = ""

        print("\n========== Planner ==========")
        print(plan)

        if "rag" in plan.tasks:
            print("\nRunning RAG Agent...")
            # rag_result = ask(question)
            rag_context = get_context(question)

        if "search" in plan.tasks:
            print("\nRunning Search Agent...")
            search_result = search_agent.search_web(question)

        print("\nRunning Generator Agent...")

        draft = generator.generate(
            question=question,
            rag_result=rag_result,
            search_result=search_result,
        )

        print("\nRunning Reviewer Agent...")

        final_answer = reviewer.review(
            question=question,
            draft=draft,
        )

        return final_answer


supervisor = SupervisorAgent()