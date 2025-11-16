from services.tpulse_api import AsyncPulseClient
from contextlib import asynccontextmanager

from router import router

import asyncio
import json
import logging

from fastapi import FastAPI

@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.pulse_client = AsyncPulseClient()
    yield
    await app.state.pulse_client.aclose()

app = FastAPI(lifespan=lifespan)

app.include_router(router, prefix='/api')

