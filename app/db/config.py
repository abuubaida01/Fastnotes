from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
import os
from fastapi import Depends
from typing import Annotated

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

db_path = os.path.join(BASE_DIR, "sqlite.db")

DATABASE_URL = f"sqlite+aiosqlite:///{db_path}"

# now we need to create enginee
# echo=True, will verbose the sql quries
engine = create_async_engine(DATABASE_URL, echo=True)


# this is like a object manager for python and sql
# expire_on_commit means that after execution of data, just implement it 
async_session = async_sessionmaker(bind=engine, expire_on_commit=False)


# this is how we manage session for each api-request for CRUD
# async def get_db():
#   async with async_session() as session:
#     yield session

async def get_db():
    session = async_session()
    print(f"Creating new AsyncSession: {id(session)}")
    try:
        async with session:
            yield session
        print(f"Session committed and closed: {id(session)}")
    except Exception as e:
        print(f"Error in session: {id(session)}, rolling back: {str(e)}")
        await session.rollback()
        raise
    finally:
        await session.close()
        print(f"Session explicitly closed: {id(session)}")

SessionDep = Annotated[AsyncSession, Depends(get_db)]