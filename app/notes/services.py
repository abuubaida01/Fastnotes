from app.db.config import async_session
from app.notes.models import Note
from sqlalchemy import select
from fastapi import HTTPException
from app.notes.schemas import *
from sqlalchemy.ext.asyncio import AsyncSession



# this service, create the object of note
async def create_note(session: AsyncSession, new_note: NoteCreate) -> NoteOut: 
  note = Note(title=new_note.title, content=new_note.content)
  session.add(note)
  await session.commit()
  await session.refresh(note)
  return note 



async def get_note(session: AsyncSession, note_id: int) -> NoteOut: 
  note = await session.get(Note, note_id)
  if not note: 
    raise HTTPException(status_code=404, detail="Note not found")
  return note


async def get_all_note(session: AsyncSession) -> list[NoteOut]: 
  statement = select(Note) # this select all the objects
  notes = await session.scalars(statement=statement) # its like to apply filter
  return notes.all() # will return all objects


async def update_note(session: AsyncSession, note_id: int, new_note: NoteUpdate) -> NoteOut: 
  note = await session.get(Note, note_id)

  if not note: 
    raise HTTPException(status_code=404, detail="Note not found")
  
  note.title = new_note.title
  note.content = new_note.content
  
  await session.commit() # this will save the current note object
  await session.refresh(note)
  return note




async def patch_note(session: AsyncSession, note_id: int, new_note: NotePatch) -> NoteOut: 
  note = await session.get(Note, note_id) 
  if not note: 
    raise HTTPException(status_code=404, detail="Note not found")
  
  if new_note.title: 
    note.title = new_note.title
  
  if new_note.content: 
    note.content = new_note.content 

  await session.commit() 
  await session.refresh(note) 

  return note



async def delete_note(session: AsyncSession, note_id: int): 
  note = await session.get(Note, note_id) 

  if not note: 
    raise HTTPException(status_code=404, detail="Note not found")
  
  await session.delete(note)
  await session.commit()
  return {"message": 'deleted'}