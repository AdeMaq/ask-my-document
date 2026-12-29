import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

load_dotenv(Path(__file__).parent.parent / ".env")

engine = create_engine(os.environ["DATABASE_URL"])


class Base(DeclarativeBase):
    pass
