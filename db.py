import enum
from pydantic import BaseModel
from datetime import datetime

class Status(enum.Enum):
    TODO = 'todo'
    IN_PROGRESS = 'in_progress'
    DONE = 'done'

class Task(BaseModel):
    id: int
    title: str
    description: str
    status: Status
    created_at: datetime

class TaskCreate(BaseModel):
    title: str
    description: str
    status: Status = Status.TODO

class TaskUpdate(BaseModel):
    status: Status
