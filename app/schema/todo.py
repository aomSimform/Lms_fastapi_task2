from pydantic import BaseModel

class TodoCreate(BaseModel):
    description: str


class TodoUpdate(BaseModel):
    description: str | None = None