import os
from dotenv import load_dotenv
from contextlib import contextmanager
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base # for orm

load_dotenv()

class DatabaseManager:
    def __init__(self):
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///./eunoia.db")
        self.engine = create_engine(
            self.database_url, 
            connect_args={"check_same_thread": False}
        )
        self.SessionLocal = sessionmaker(
            autocommit=False, 
            autoflush=False, 
            bind=self.engine
        )
        self.Base = declarative_base()

    def create_tables(self):
        self.Base.metadata.create_all(bind=self.engine) # create tables described in classes 

    @contextmanager
    def get_session(self): # auto open/close & commit/rollback
        session = self.SessionLocal()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    def get_db(self): # manual operation, specially for FastAPI
        db = self.SessionLocal()
        try:
            yield db
        finally:
            db.close()

database = DatabaseManager()

# aliases for easy import
Base = database.Base
get_db = database.get_db

if __name__ == "__main__":
    database.create_tables()