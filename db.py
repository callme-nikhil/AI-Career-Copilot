import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

# DATABASE_URL set na ho to local SQLite file use hoti hai
DATABASE_URL = os.getenv("DATABASE_URL") or "sqlite:///career_copilot.db"
connect_args = {"ssl": {"ssl": True}} if DATABASE_URL.startswith("mysql") else {}

engine = create_engine(DATABASE_URL, pool_pre_ping=True, connect_args=connect_args)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()
