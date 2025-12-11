from sqlmodel import SQLModel
from pydantic import EmailStr


class UserCreate(SQLModel):
    email: EmailStr
    full_name: str
