# Async Notes App

A simple **note-taking application** built to practice **FastAPI** with an **async stack**.
This project demonstrates how to design clean **CRUD services** with **FastAPI, SQLAlchemy (async), Alembic, Pydantic, and AsyncIO** using **SQLite** as the database.

---

## Features

* **Create Note** – Add a new note
* **Get Note** – Retrieve a single note by ID
* **Get All Notes** – List all notes
* **Update Note (PUT)** – Replace an existing note
* **Patch Note** – Partially update an existing note
* **Delete Note** – Remove a note

---

## API Endpoints

| Method   | Endpoint           | Description              | Response Model  |
| -------- | ------------------ | ------------------------ | --------------- |
| `POST`   | `/notes`           | Create a new note        | `NoteOut`       |
| `GET`    | `/notes/{note_id}` | Get a note by ID         | `NoteOut`       |
| `GET`    | `/notes`           | Get all notes            | `List[NoteOut]` |
| `PUT`    | `/notes/{note_id}` | Update a note completely | `NoteOut`       |
| `PATCH`  | `/notes/{note_id}` | Update a note partially  | `NoteOut`       |
| `DELETE` | `/notes/{note_id}` | Delete a note            | `None`          |

---

## Database & Session Management

We use **SQLite (async)** with SQLAlchemy for persistence.
The `get_db()` dependency ensures a clean session lifecycle per request:

```python
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from fastapi import Depends
from typing import Annotated
import os

# Database path & engine
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "sqlite.db")
DATABASE_URL = f"sqlite+aiosqlite:///{db_path}"
engine = create_async_engine(DATABASE_URL, echo=True)

# Session factory
async_session = async_sessionmaker(bind=engine, expire_on_commit=False)

# Dependency for request lifecycle
async def get_db():
    async with async_session() as session:
        try:
            yield session
        except:
            await session.rollback()
            raise
        finally:
            await session.close()

SessionDep = Annotated[AsyncSession, Depends(get_db)]
```

## This ensures:

* A **new session per request**
* **Automatic rollback on errors**
* **Session closed after completion**

---

## Tech Stack

* **FastAPI** – Web framework
* **SQLAlchemy (Async)** – ORM
* **Alembic** – Database migrations
* **Pydantic** – Data validation & schemas
* **SQLite + aiosqlite** – Database backend
* **AsyncIO** – Async execution

---

## Purpose

This project was created to **practice FastAPI with a real-world async example** and understand:

* Writing **async CRUD services**
* Managing **database sessions cleanly**
* Structuring **FastAPI projects** for maintainability

---