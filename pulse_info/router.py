from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse
from models import Post, Posts

import json

router = APIRouter()

@router.get('', response_model=Posts)
async def post_by_ticker(request: Request, ticker: str = "SBER"):
    r = await request.app.state.pulse_client.get_posts_by_ticker(ticker)
    if r['status'] == 'Ok':
        posts = Posts(**r['payload'])
        return posts
    return JSONResponse(status_code=400, content={'status': 'error', 'message:': f"Ошибка:{r['payload']['message']}"})


@router.get('/tinv')
async def tinv_post_by_ticker(request: Request, ticker: str = "SBER"):
    r = await request.app.state.pulse_client.get_posts_by_ticker(ticker)
    return r
