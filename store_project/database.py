from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = 'postgresql://postgres:3310@localhost:5432/store'
engine = create_engine(db_url)
SessionLocal = sessionmaker(autoflush=False, bind = engine)