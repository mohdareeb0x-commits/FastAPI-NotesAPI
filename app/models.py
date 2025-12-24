from sqlalchemy import Column, Integer, String, Boolean
from app.database import Base
from datetime import datetime
# Import necessary modules


# Define the Note model
class Note(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(String(1024), nullable=True)
    completed = Column(Boolean, default=False)
    created_at = Column(String(255), default=datetime.utcnow().isoformat())