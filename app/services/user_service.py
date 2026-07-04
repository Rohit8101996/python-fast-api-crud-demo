from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.repositories.user_repo import UserRepository

# Service layer (like @Service)
class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, user_data: UserCreate):
        user = User(name=user_data.name, email=user_data.email)
        return self.repo.save(user)

    def get_user(self, user_id: int):
        return self.repo.find_by_id(user_id)

    def list_users(self):
        return self.repo.find_all()

    def delete_user(self, user_id: int):
        return self.repo.delete(user_id)
