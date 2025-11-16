from fastapi import APIRouter, Request
from src.llm.tpulse_api import get_prompt_by_ticker


router = APIRouter(prefix="/api/v1")

@router.get("/health")
async def health_check():
    return {"status": "ok"}

@router.get('')
async def get_info(request: Request, ticker: str = "SBER"):
    prompt = await get_prompt_by_ticker(ticker)
    answer = request.app.state.llm_client.get_response(prompt)
    print(answer)
    return answer
