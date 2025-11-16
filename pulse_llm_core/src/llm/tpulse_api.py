import httpx
import asyncio
import os
from models import Prompt
from pydantic import BaseModel
from typing import List

BASE_URL = os.getenv("TPULSE_BASE_URL", "http://pulse_info:8000/api")

async def get_info_by_ticker(ticker: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(BASE_URL, params={"ticker": ticker})
        response.raise_for_status()
        return response.json()

async def get_prompt_by_ticker(ticker: str) -> Prompt:
    response = await get_info_by_ticker(ticker)
    data = {
        "ticker": ticker,
    }
    briefName = ""
    instruments = response['items'][0]['content']['instruments']
    for instrument in instruments:
        if instrument['ticker'] == ticker:
            briefName = instrument['briefName']
            break
    data['briefName'] = briefName
    texts = []
    items = response['items']
    for item in items:
        text = item['content']['text']
        texts.append(text)
    data['texts'] = texts
    prompt = Prompt(**data)
    return prompt

if __name__ == "__main__":
    async def main():
        print(await get_prompt_by_ticker("SBER"))

    from pydantic import BaseModel
    from typing import List


    class Prompt(BaseModel):
        ticker: str
        briefName: str
        texts: List[str]
    
    asyncio.run(main())
