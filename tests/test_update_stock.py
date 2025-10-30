"""Pruebas de actualización de stock."""

import json
from inventario.models import Product

def test_update_stock_valid(client, db_session):
    """Probar la actualización válida de stock."""
    # Crear producto de prueba
    product = Product(nombre="Test Product", precio=10.0, stock=5)
    db_session.session.add(product)
    db_session.session.commit()
    
    data = {"stock": 20}
    response = client.put(
        f"/api/productos/{product.id}/stock",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 200
    assert response.json["stock"] == 20
    
    # Verificar en base de datos
    updated_product = Product.query.get(product.id)
    assert updated_product.stock == 20

def test_update_stock_not_found(client, db_session):
    """Probar actualización de stock en producto inexistente."""
    data = {"stock": 20}
    response = client.put(
        "/api/productos/999/stock",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 404

def test_update_stock_negative(client, db_session):
    """Probar actualización de stock con valor negativo."""
    # Crear producto de prueba
    product = Product(nombre="Test Product", precio=10.0, stock=5)
    db_session.session.add(product)
    db_session.session.commit()
    
    data = {"stock": -10}
    response = client.put(
        f"/api/productos/{product.id}/stock",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 400
    assert "errors" in response.json