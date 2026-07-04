from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config.settings import settings

# DB engine (like DataSource bean)
engine = create_engine(settings.database_url, connect_args={"check_same_thread": False})

# Session factory (like EntityManagerFactory)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()
