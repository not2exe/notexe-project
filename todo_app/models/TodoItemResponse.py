from pydantic import BaseModel
from typing import Optional


class TodoItemResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool

