from pydantic import BaseModel
from typing import List


class Prompt(BaseModel):
    ticker: str
    briefName: str
    texts: List[str]
