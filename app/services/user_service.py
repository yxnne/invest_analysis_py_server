from sqlmodel import Session
from app.schemas.user import UserCreate
from app.repositories.user_repository import (
    create_user as repo_create_user,
    get_user_by_id as repo_get_user_by_id,
    list_users as repo_list_users,
)
from app.models.user import User


def create_user(db: Session, user_in: UserCreate) -> User:
    user = repo_create_user(db, user_in)
    return user


def get_user(db: Session, user_id: int) -> User | None:
    user = repo_get_user_by_id(db, user_id)
    return user


def list_users(db: Session, limit: int = 50, offset: int = 0) -> list[User]:
    users = repo_list_users(db, limit=limit, offset=offset)
    return users
