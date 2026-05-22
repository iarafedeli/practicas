from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Definís las credenciales por separado de forma limpia
DB_USER = "admin"
DB_PASS = "admin123"
DB_HOST = "localhost"
DB_PORT = 5432
DB_NAME = "questions_db"

# 2. Usás URL.create() para que SQLAlchemy arme el string perfecto por vos
DATABASE_URL = URL.create(
    drivername="postgresql+pg8000", # Tu driver seguro
    username=DB_USER,
    password=DB_PASS,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

# 3. Creás el engine normalmente pasándole el objeto URL
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()