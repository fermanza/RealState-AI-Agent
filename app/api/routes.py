from fastapi import APIRouter
from app.models.chat import ChatRequest
from app.graph import agent

router = APIRouter()


@router.post("/chat")
def chat(request: ChatRequest):

    response = agent.invoke(
        {
            "messages": [
                (
                    "user",
                    request.question
                )
            ]
        },
        config={
            "configurable": {
                "thread_id": request.thread_id
            }
        }
    )

    return {
        "answer": response["messages"][-1].content
    }