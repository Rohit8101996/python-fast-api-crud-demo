from sqlalchemy import Column, Integer, String
from app.config.db import Base

# User entity (like @Entity class User)
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
