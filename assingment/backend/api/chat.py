from fastapi import APIRouter
from models.schemas import ChatRequest, ChatResponse
from agent.scheduling_agent import SchedulingAgent
router = APIRouter()

agent = SchedulingAgent()

@router.post("/converse", response_model=ChatResponse)
def converse(req: ChatRequest):
    reply, follow_up = agent.handle_message(req.user_input, req.context or {})
    return {"reply": reply, "follow_up": follow_up}
