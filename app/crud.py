from sqlalchemy.orm import Session
from app import models
from app.schema import NoteCreate, NoteUpdate, NoteOut

# Import necessary modules


def create_note(db: Session, note: NoteCreate):
    """To create a new note"""
    db_note = models.Note(title=note.title, description=note.description)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


def get_notes(db: Session):
    """To get all notes"""
    return db.query(models.Note).all()


def get_note_by_id(db: Session, note_id: int):
    """To get a note by ID"""
    return db.query(models.Note).filter(models.Note.id == note_id).first()


def update_note(db: Session, note_id: int, note: NoteUpdate):
    """To update a note by ID"""
    db_note = get_note_by_id(db, note_id)
    if not db_note:
        return None

    db_note.title = note.title
    db_note.description = note.description
    db.commit()
    db.refresh(db_note)
    return db_note


def delete_note(db: Session, note_id: int):
    """To delete a note by ID"""
    db_note = get_note_by_id(db, note_id)
    if not db_note:
        return None

    db.delete(db_note)
    db.commit()
    return db_note
