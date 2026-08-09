# app/routers/notes.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.notes import Note
from app.schemas.notes import NoteCreate, NoteResponse

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

@router.post("/", response_model=NoteResponse, status_code=201)
def create_note(note: NoteCreate, db: Session = Depends(get_db)):
    """The create_note function is an endpoint that allows users to create a new note. It takes a NoteCreate object as input, which contains the title, content, category, and optional is_pinned status of the note. The function uses a database session (db) to add the new note to the database. After adding the note, it commits the transaction and refreshes the db_note object to retrieve the newly created note's details. Finally, it returns the db_note object, which will be serialized into a NoteResponse model for the API response."""
    db_note = Note(title=note.title, content=note.content, category=note.category, is_pinned=note.is_pinned)
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note


@router.get("/", response_model=list[NoteResponse])
def get_notes(category: Optional[str] = None, db: Session = Depends(get_db)):
    """The get_notes function is an endpoint that retrieves a list of notes from the database. It accepts an optional category parameter, which allows users to filter notes by their category. If a category is provided, the function queries the database for notes that match the specified category. If no category is provided, it retrieves all notes from the database. The function returns a list of NoteResponse models, which will be serialized into JSON for the API response."""
    if category:
        notes = db.query(Note).filter(Note.category == category).all()
    else:
        notes = db.query(Note).all()
    return notes

@router.get("/{note_id}", response_model=NoteResponse)
def get_note(note_id: int, db: Session = Depends(get_db)):
    """The get_note function is an endpoint that retrieves a specific note from the database based on its unique identifier (note_id). It takes the note_id as a path parameter and uses a database session (db) to query the database for the corresponding note. If the note with the specified note_id is found, it returns the note as a NoteResponse model, which will be serialized into JSON for the API response. If the note is not found, it raises an HTTPException with a 404 status code and an appropriate error message."""
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    return db_note


@router.delete("/{note_id}", status_code=204)
def delete_note(note_id: int, db: Session = Depends(get_db)):
    """The delete_note function is an endpoint that allows users to delete a specific note from the database based on its unique identifier (note_id). It takes the note_id as a path parameter and uses a database session (db) to query the database for the corresponding note. If the note with the specified note_id is found, it deletes the note from the database and commits the transaction. If the note is not found, it raises an HTTPException with a 404 status code and an appropriate error message. The function returns a 204 No Content status code upon successful deletion."""
    db_note = db.query(Note).filter(Note.id == note_id).first()
    if db_note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(db_note)
    db.commit()
    return None

