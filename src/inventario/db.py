"""Helper de inicialización de la base de datos."""

from .app import db

def init_db(app):
    """Inicializar la base de datos."""
    with app.app_context():
        db.create_all()