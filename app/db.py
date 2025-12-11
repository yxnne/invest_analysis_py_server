import os
from sqlmodel import SQLModel, create_engine, Session


DEFAULT_DB_URL = (
    "postgresql+psycopg://admin:123456@localhost:5432/local_invest_server"
)


_engine = None


def get_database_url() -> str:
    return os.getenv("DATABASE_URL", DEFAULT_DB_URL)


def configure_engine():
    global _engine
    url = get_database_url()
    connect_args = {}
    if url.startswith("sqlite"):
        connect_args = {"check_same_thread": False}
    _engine = create_engine(url, echo=False, connect_args=connect_args)


def get_engine():
    global _engine
    if _engine is None:
        configure_engine()
    return _engine


def get_db():
    db = Session(get_engine())
    try:
        yield db
    finally:
        db.close()


def init_db():
    from app.models.user import User  # noqa: F401
    configure_engine()
    SQLModel.metadata.create_all(bind=get_engine())
