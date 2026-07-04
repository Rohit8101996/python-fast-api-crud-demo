import app
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from app.config.db import Base, engine, SessionLocal
from app.schemas.user import UserCreate, UserRead
from app.services.user_service import UserService
from app.models.user import User

# Create DB tables (like spring.jpa.hibernate.ddl-auto=update)
Base.metadata.create_all(bind=engine)
# --only this when persistence store

# @app.on_event("startup")
# def on_startup():
#     Base.metadata.create_all(bind=engine)

# Initialize FastAPI app (like @SpringBootApplication)
app = FastAPI()

# Dependency injection for DB session (like @Autowired EntityManager)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Controller endpoints (like @RestController)
@app.post("/users/", response_model=UserRead)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    return UserService(db).create_user(user)

@app.get("/users/{user_id}", response_model=UserRead)
def read_user(user_id: int, db: Session = Depends(get_db)):
    return UserService(db).get_user(user_id)

@app.get("/users/", response_model=list[UserRead])
def list_users(db: Session = Depends(get_db)):
    return UserService(db).list_users()

@app.delete("/users/{user_id}", response_model=UserRead)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    return UserService(db).delete_user(user_id)
