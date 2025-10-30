"""Database session management."""
from contextlib import contextmanager
from typing import Generator
from .app import db

@contextmanager
def session_scope() -> Generator:
    """Provide a transactional scope around a series of operations."""
    try:
        yield db.session
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    finally:
        db.session.close()