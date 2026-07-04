# from app.llm import llm


# def search(state):

#     prompt = f"""
# Give recent information about

# {state["question"]}
# """

#     response = llm.invoke(prompt)

#     return {

#         "web_result": response.content

#     }


from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from tavily import TavilyClient

from app.config import (
    GOOGLE_API_KEY,
    GEMINI_MODEL,
    TAVILY_API_KEY,
)
from app.prompts.search import SEARCH_PROMPT


class SearchAgent:
    """
    Search Agent responsible for retrieving
    recent information from the web.
    """

    def __init__(self):
        self.client = TavilyClient(api_key=TAVILY_API_KEY)

        self.llm = ChatGoogleGenerativeAI(
            model=GEMINI_MODEL,
            google_api_key=GOOGLE_API_KEY,
            temperature=0,
        )

        self.prompt = ChatPromptTemplate.from_messages(
            [
                ("system", SEARCH_PROMPT),
                (
                    "human",
                    "Question:\n{question}\n\nSearch Results:\n{search_results}",
                ),
            ]
        )

        self.chain = self.prompt | self.llm

    def search_web(self, question: str) -> str:
        """
        Search the web and summarize the results.
        """

        search_response = self.client.search(
            query=question,
            max_results=5,
        )

        search_results = "\n\n".join(
            f"Title: {result['title']}\n"
            f"URL: {result['url']}\n"
            f"Content: {result['content']}"
            for result in search_response["results"]
        )

        response = self.chain.invoke(
            {
                "question": question,
                "search_results": search_results,
            }
        )

        return response.content


search_agent = SearchAgent()