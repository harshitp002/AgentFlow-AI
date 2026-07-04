# from app.llm import llm


# def generator(state):

#     prompt = f"""
# Question:

# {state["question"]}

# Plan:

# {state["plan"]}

# Context:

# {state["context"]}

# Web:

# {state["web_result"]}

# Generate a professional report.

# Include

# Executive Summary

# Detailed Explanation

# Pros

# Cons

# References
# """

#     response = llm.invoke(prompt)

#     return {

#         "answer": response.content

#     }


from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GOOGLE_API_KEY, GEMINI_MODEL
from app.prompts.generator import GENERATOR_PROMPT


class GeneratorAgent:
    """
    Generator Agent responsible for combining
    information from multiple sources into
    one coherent answer.
    """

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GOOGLE_API_KEY,
            temperature=0,
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", GENERATOR_PROMPT),
                (
                    "human",
                    """
Question:
{question}

RAG Information:
{rag_result}

Search Information:
{search_result}
""",
                ),
            ]
        )

        self.chain = self.prompt | self.llm

    def generate(
        self,
        question: str,
        rag_result: str = "",
        search_result: str = "",
    ) -> str:

        response = self.chain.invoke(
            {
                "question": question,
                "rag_result": rag_result,
                "search_result": search_result,
            }
        )

        return response.content


generator = GeneratorAgent()