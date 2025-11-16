from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from aiogram.enums import ParseMode

import httpx
import re
import os

from src.keyboards.user_keyboards import start_keyboard

router = Router()

def escape_md_v2(text: str) -> str:
    to_escape = r"_*[]()~`>#+-=|{}.!"
    return ''.join('\\' + ch if ch in to_escape else ch for ch in text)

@router.message(CommandStart())
async def start(message: Message):
    await message.answer("Это команда старт", reply_markup=start_keyboard)

@router.message(Command("help"))
@router.message(F.text == "Помощь")
async def help(message: Message):
    await message.answer(f"Доступные команды:\n/start\n/help", reply_markup=start_keyboard)

@router.message()
async def ticker(message: Message):
    ticker_text = message.text
    if ticker_text is None or re.fullmatch(r"[A-Z0-9]+", ticker_text) is None:
        await message.answer("Введён некорректный тикер")
        return
    try:
        llm_service_url = os.getenv("LLM_SERVICE_URL", "http://pulse_llm_core:7999/api/v1")
        async with httpx.AsyncClient() as client:
            response = await client.get(
                llm_service_url,
                params={"ticker": ticker_text},
                timeout=50,
            )
            response.raise_for_status()
            data = response.json()
            text = data.get('text') if isinstance(data, dict) else None
            if not isinstance(text, str):
                await message.answer("Произошла ошибка: некорректный ответ сервиса")
                return
            safe_text = escape_md_v2(text)
            await message.answer(safe_text, parse_mode=ParseMode.MARKDOWN_V2)
    except Exception as e:
        await message.answer(f"Произошла ошибка: {e}")
    
