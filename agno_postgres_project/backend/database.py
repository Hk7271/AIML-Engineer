from sqlalchemy import create_engine, Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

DB_URL = "postgresql://postgres:123456@localhost:5432/agno_agent1_db"

engine = create_engine(DB_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class UIEntry(Base):
    __tablename__ = "ui_entries"
    id = Column(Integer, primary_key=True, index=True)
    user_input = Column(String, unique=True) 
    if_status = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Postgres Tables Created: 'ui_entries'")

if __name__ == "__main__":
    init_db()