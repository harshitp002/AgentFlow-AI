from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GOOGLE_API_KEY, GEMINI_MODEL
from app.prompts.reviewer import REVIEWER_PROMPT


class ReviewerAgent:
    """
    Reviewer Agent responsible for improving
    the final draft without changing its meaning.
    """

    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GOOGLE_API_KEY,
            temperature=0,
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", REVIEWER_PROMPT),
                (
                    "human",
                    """
Question:
{question}

Draft Answer:
{draft}
""",
                ),
            ]
        )

        self.chain = self.prompt | self.llm

    def review(
        self,
        question: str,
        draft: str,
    ) -> str:
        """
        Review and improve the generated answer.
        """

        response = self.chain.invoke(
            {
                "question": question,
                "draft": draft,
            }
        )

        return response.content


reviewer = ReviewerAgent()