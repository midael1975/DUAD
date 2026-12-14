from sqlalchemy import create_engine
from  sqlalchemy.orm import declarative_base

DATABASE_URL = "postgresql://postgres:midael#1975@localhost:5432/rentacar"

engine = create_engine(
    DATABASE_URL,
    echo=False)
   
Base = declarative_base()