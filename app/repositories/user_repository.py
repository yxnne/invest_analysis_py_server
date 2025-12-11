from sqlmodel import Session, select
from app.models.user import User
from app.schemas.user import UserCreate


def create_user(db: Session, user_in: UserCreate) -> User:
    user = User(email=user_in.email, full_name=user_in.full_name)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_by_id(db: Session, user_id: int) -> User | None:
    stmt = select(User).where(User.id == user_id)
    return db.exec(stmt).first()


def list_users(db: Session, limit: int = 50, offset: int = 0) -> list[User]:
    stmt = select(User).offset(offset).limit(limit)
    return list(db.exec(stmt).all())
