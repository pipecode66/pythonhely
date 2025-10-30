"""Pruebas de casos extremos."""

import json
import pytest
from inventario.models import Product
from inventario.app import db

def test_create_product_db_error(client, db_session, mocker):
    """Probar error de base de datos al crear producto."""
    # Simular error en commit
    mocker.patch.object(db.session, 'commit', side_effect=Exception("DB Error"))
    
    data = {
        "nombre": "Test Product",
        "precio": 100.50,
        "stock": 10
    }
    
    response = client.post(
        "/api/productos",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 422

def test_update_stock_missing_field(client, db_session):
    """Probar actualización de stock sin enviar el campo stock."""
    product = Product(nombre="Test Product", precio=10.0, stock=5)
    db_session.session.add(product)
    db_session.session.commit()
    
    data = {}  # Datos vacíos
    response = client.put(
        f"/api/productos/{product.id}/stock",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 400

def test_create_product_invalid_json(client, db_session):
    """Probar envío de JSON inválido al crear producto."""
    response = client.post(
        "/api/productos",
        data="invalid json",
        content_type="application/json"
    )
    
    assert response.status_code == 400