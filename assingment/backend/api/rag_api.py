from fastapi import APIRouter
from pydantic import BaseModel
from rag.faq_rag import query_faq
router = APIRouter()
class FAQRequest(BaseModel):
    question: str
class FAQResponse(BaseModel):
    query: str
    answers: list
@router.post('/faq', response_model=FAQResponse)
def faq(req: FAQRequest):
    answers = query_faq(req.question, top_k=3)
    return {"query": req.question, "answers": answers}
