from pydantic import BaseModel, Field


class GraphState(BaseModel):
    question: str

    tasks: list[str] = Field(default_factory=list)
    reason: str = ""

    rag_result: str = ""
    search_result: str = ""

    draft: str = ""

    final_answer: str = ""