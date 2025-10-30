"""Configuración de pruebas."""

import pytest
from inventario.app import create_app, db

@pytest.fixture
def app():
    """Fixture que provee una aplicación de prueba."""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })
    
    return app

@pytest.fixture
def client(app):
    """Fixture que provee un cliente de prueba."""
    return app.test_client()

@pytest.fixture
def db_session(app):
    """Fixture que provee una sesión de base de datos limpia."""
    with app.app_context():
        db.create_all()
        try:
            yield db
        finally:
            db.session.remove()
            db.drop_all()
            db.engine.dispose()