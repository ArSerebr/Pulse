import asyncio
import logging

from aiogram import Bot, Dispatcher
import os
from dotenv import load_dotenv
from src.handlers.user_handlers import router as user_router

load_dotenv()
TOKEN = os.getenv("BOT_TOKEN")

def on_startup():
    logging.basicConfig(level=logging.INFO)
    logging.info("starting bot") 

def on_shutdown():
    pass

async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not set in environment variables")
    bot = Bot(token=TOKEN)
    dp = Dispatcher()
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    dp.include_router(user_router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())