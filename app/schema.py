from pydantic import BaseModel

class Base(BaseModel):
    title: str
    description: str | None = None
    completed: str

class TaskBase(Base):
    pass    

