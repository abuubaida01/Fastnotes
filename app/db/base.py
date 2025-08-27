from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import AsyncAttrs

class Base(AsyncAttrs, DeclarativeBase): 
  pass

# in order to create automatic migraiton files by alembic
# I need to add those apps model here 
# so that alembic an auto-detect from it
# other option is to import them into env.py file of alembic
from app.notes import models as notes_model