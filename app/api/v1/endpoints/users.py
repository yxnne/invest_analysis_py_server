from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from app.db import get_db
from app.schemas.user import UserCreate
from app.services.user_service import create_user, get_user, list_users
from app.models.user import User


router = APIRouter(prefix="/users", tags=["users"])


@router.post("/", response_model=User)
def create_user_endpoint(payload: UserCreate, db: Session = Depends(get_db)):
    return create_user(db, payload)


@router.get("/{user_id}", response_model=User)
def get_user_endpoint(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.get("/", response_model=list[User])
def list_users_endpoint(
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
):
    return list_users(db, limit=limit, offset=offset)
