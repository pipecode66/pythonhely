"""Pruebas de creación de productos."""

import json
import pytest
from inventario.models import Product

def test_create_valid_product(client, db_session):
    """Probar la creación de un producto válido."""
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
    
    assert response.status_code == 201
    assert response.json["nombre"] == data["nombre"]
    assert response.json["precio"] == data["precio"]
    assert response.json["stock"] == data["stock"]
    assert "id" in response.json
    
    product = db.session.get(Product, response.json["id"])
    assert product is not None

def test_create_product_empty_name(client, db_session):
    """Probar la creación de un producto con nombre vacío."""
    data = {
        "nombre": "",
        "precio": 100.50,
        "stock": 10
    }
    
    response = client.post(
        "/api/productos",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 400
    assert "errors" in response.json

def test_create_product_negative_price(client, db_session):
    """Probar la creación de un producto con precio negativo."""
    data = {
        "nombre": "Test Product",
        "precio": -10.50,
        "stock": 10
    }
    
    response = client.post(
        "/api/productos",
        data=json.dumps(data),
        content_type="application/json"
    )
    
    assert response.status_code == 400
    assert "errors" in response.json