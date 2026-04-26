
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# db_url = "postgresql://postgres:0000@localhost:5432/fastapi_db"
db_url = "postgresql://postgres:postgres@localhost:5432/fastapi_db"
engine = create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)



