from pydantic import BaseModel, ConfigDict
from datetime import datetime


class CreateTask(BaseModel):
    topic: str 
    description:str
    model_config = ConfigDict(
        from_attributes=True
    )



class TaskResponseModel(CreateTask):
    id: int
    created_at: datetime
    model_config = ConfigDict(
        from_attributes=True
    )

class TaskUpdateModel(BaseModel):
    topic:str|None = None
    description: str|None = None


