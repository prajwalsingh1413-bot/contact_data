from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase
# - create_async_engine — creates an async connection to PostgreSQL
#   - AsyncSession — represents a single database session (like a conversation with the DB)    
#   - sessionmaker — a factory that creates sessions
#   - DeclarativeBase — base class for defining your tables (like Mongoose Schema)
from dotenv import load_dotenv
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_async_engine(DATABASE_URL, echo=True)

#  - engine — the core connection to your database
#   - echo=True — prints all SQL queries in the terminal (useful for learning/debugging)       


AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

#  - AsyncSessionLocal — creates a session for each request
#   - expire_on_commit=False — allows you to read data immediately after creating/updating
#     without needing a full commit-refresh cycle (makes life easier)

class Base(DeclarativeBase):
    pass

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

#   - This is a dependency — FastAPI will call this automatically and inject the session into  
#   your route functions
#   - yield means "give this session to whoever needs it, then clean up after"
#   - Think of it as a helper that opens and closes DB connections for you automatically            