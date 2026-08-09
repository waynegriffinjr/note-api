# app/schemas/notes.py
from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime

class NoteCreate(BaseModel):
    title    : str = Field(..., max_length=200)
    content  : str = Field(..., max_length=2000)
    category : str = Field(..., max_length=50)
    is_pinned: Optional[bool] = False
    
class NoteResponse(BaseModel):
    id        : int
    title     : str
    content   : str
    category  : str
    is_pinned : bool
    created_at: datetime # The created_at field is of type datetime, which will store the timestamp of when the note was created. This field is automatically populated by the database using the server_default=func.now() in the Note model, ensuring that each note has a creation timestamp without requiring manual input.

    model_config = ConfigDict(from_attributes=True)
    # This model_config allows the NoteResponse schema to be populated from ORM models, enabling seamless conversion between SQLAlchemy models and Pydantic schemas.