from pydantic import BaseModel
from datetime import datetime
from typing import Optional


# Define Pydantic models for Note
class NoteBase(BaseModel):
    title: str
    description: Optional[str] = None


# Models for creating notes
class NoteCreate(NoteBase):
    pass


# Model for updating a note
class NoteUpdate(NoteBase):
    pass


# Model for outputting note data
class NoteOut(NoteBase):
    id: int
    created_at: datetime

    # Create configuration to work with ORM mode
    class Config:
        orm_mode = True
