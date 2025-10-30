"""Environment setup para Behave."""

from inventario.app import create_app, db

def before_all(context):
    """Setup before all scenarios."""
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:"
    })
    context.app = app
    context.client = app.test_client()

def before_scenario(context, scenario):
    """Setup before each scenario."""
    with context.app.app_context():
        db.create_all()

def after_scenario(context, scenario):
    """Cleanup after each scenario."""
    with context.app.app_context():
        db.session.remove()
        db.drop_all()