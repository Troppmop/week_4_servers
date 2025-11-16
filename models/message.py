from pydantic import BaseModel
from typing import Literal
#models
class Message(BaseModel):
    text: str

class CaeserMSG(Message):
    offset: int
    mode: Literal['encrypt','decrypt']