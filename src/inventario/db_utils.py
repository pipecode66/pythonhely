"""Database helper functions."""

from contextlib import contextmanager
from typing import Generator
from . import db

@contextmanager
def db_context() -> Generator:
    """Provide a transactional scope around a series of operations."""
    try:
        yield db.session
        db.session.commit()
    except Exception:
        db.session.rollback()
        raise
    finally:
        db.session.close()