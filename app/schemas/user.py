from pydantic import BaseModel

# Input DTO
class UserCreate(BaseModel):
    name: str
    email: str

# Output DTO
class UserRead(UserCreate):
    id: int

    class Config:
        orm_mode = True
