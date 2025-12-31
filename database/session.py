import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
from contextlib import asynccontextmanager
from fastapi import FastAPI
# Load environment variables from .env
load_dotenv()

# Get database URL from .env
DATABASE_URL = os.getenv("DATABASE_URL")

# Create async engine for database connection
engine = create_async_engine(DATABASE_URL)
# Create base class for models to inherit
Base = declarative_base()
# Create async session factory to interact with DB
async_session = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

# Function to create all tables in database
async def createalltables():
    async with engine.begin() as connection:
        # Synchronously create tables
        await connection.run_sync(Base.metadata.create_all) 


# Async context manager for FastAPI lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup actions
    await createalltables()
    yield
    # 🔹 Shutdown (optional cleanup)
    # await engine.dispose() # Close engine if needed
    # Dependency to get DB session in route handlers
    await engine.dispose()
    
async def get_db_session():
    async with async_session() as session:
        yield session # Provide session to routes 
