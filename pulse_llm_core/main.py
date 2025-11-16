from fastapi import FastAPI
from router import router
from contextlib import asynccontextmanager
import os
from src.llm.llm_api import LLM
from dotenv import load_dotenv
import logging

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting up...")
    app.state.llm_client = LLM()
    yield
    pass

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY is not set")

app = FastAPI(lifespan=lifespan)
app.include_router(router)