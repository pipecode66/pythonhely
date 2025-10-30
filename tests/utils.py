"""Test utilities and helpers."""
from typing import Any, Dict

from inventario.models import Product

def create_test_product(db_session, **kwargs) -> Dict[str, Any]:
    """Create a test product and return its dictionary representation."""
    defaults = {
        "nombre": "Test Product",
        "precio": 100.50,
        "stock": 10
    }
    data = {**defaults, **kwargs}
    
    product = Product(**data)
    db_session.session.add(product)
    db_session.session.commit()
    
    return product.to_dict()