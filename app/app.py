from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import engine, Base
from app import schema, crud
from app.deps import get_db
# Import models to register them with SQLAlchemy


# Create the database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI()


@app.post("/notes", response_model=schema.NoteOut)
def create_note(note: schema.NoteCreate, db: Session = Depends(get_db)):
    """To create a new note"""
    return crud.create_note(db, note)


@app.get("/notes", response_model=list[schema.NoteOut])
def list_notes(db: Session = Depends(get_db)):
    """To get all notes"""
    return crud.get_notes(db)


@app.get("/notes/{note_id}", response_model=schema.NoteOut)
def get_note(note_id: int, db: Session = Depends(get_db)):
    """To get a note by ID"""
    note = crud.get_note_by_id(db, note_id)
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note


@app.put("/notes/{note_id}", response_model=schema.NoteOut)
def update_note(note_id: int, note: schema.NoteUpdate, db: Session = Depends(get_db)):
    """To update a note by ID"""
    updated = crud.update_note(db, note_id, note)
    if not updated:
        raise HTTPException(status_code=404, detail="Note not found")
    return updated


@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """To delete a note by ID"""
    deleted = crud.delete_note(db, note_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")
    return {"message": "Note deleted"}
