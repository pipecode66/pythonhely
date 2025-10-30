"""API REST de inventario con pipeline de testing profesional."""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_paginate import Pagination

db = SQLAlchemy()

def create_app(config=None):
    """Create Flask application."""
    app = Flask(__name__)
    
    # Default configuration
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///inventario.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    
    if config:
        app.config.update(config)
    
    db.init_app(app)
    
    # Registrar blueprints
    from .routes import api_bp
    app.register_blueprint(api_bp)
    
    # Crear tablas
    with app.app_context():
        db.create_all()
    
    return app