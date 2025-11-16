from pydantic import BaseModel
import json
from typing import Any, Optional, List

import asyncio


class Instrument(BaseModel):
    type: str
    ticker: str
    briefName: str
    price: float
    id: str

class Content(BaseModel):
    type: str
    text: str
    instruments: List[Instrument]


class Post(BaseModel):
    id: str
    inserted: str
    content: Content

class Posts(BaseModel):
    items: List[Post]


