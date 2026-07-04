from fastapi import APIRouter

from app.schemas.chat import *

from app.services.graph_service import GraphService

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)

def chat(request: ChatRequest):

    return GraphService.run(

        request.question

    )