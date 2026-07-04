# from app.llm import llm


# def planner(state):

#     question = state["question"]

#     prompt = f"""
# You are an AI Project Planner.

# Analyze the user's request.

# Return:

# 1. Whether document retrieval is needed.
# 2. Whether web search is needed.
# 3. Execution plan.

# Question:

# {question}
# """

#     response = llm.invoke(prompt)

#     return {
#         "plan": response.content
#     }



from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GEMINI_MODEL, GOOGLE_API_KEY
from app.prompts.planner import PLANNER_PROMPT
from app.schemas.planner import PlannerOutput


class PlannerAgent:
    """
    Planner Agent responsible for deciding which tools
    should be executed to answer the user's question.
    """

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GOOGLE_API_KEY,
            temperature=0,
        )

        self.structured_llm = self.llm.with_structured_output(
            PlannerOutput
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", PLANNER_PROMPT),
                ("human", "{question}"),
            ]
        )

        self.chain = self.prompt | self.structured_llm

    def plan(self, question: str) -> PlannerOutput:
        """
        Generate an execution plan for the given user question.

        Args:
            question: User's query.

        Returns:
            PlannerOutput containing the tasks and reasoning.
        """
        return self.chain.invoke(
            {
                "question": question
            }
        )


planner = PlannerAgent()