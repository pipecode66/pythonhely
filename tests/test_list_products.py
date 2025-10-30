"""Pruebas de listado de productos."""

import json
from inventario.models import Product

def test_list_products_empty(client, db_session):
    """Probar el listado de productos cuando no hay productos."""
    response = client.get("/api/productos")
    
    assert response.status_code == 200
    assert len(response.json["productos"]) == 0
    assert response.json["total"] == 0

def test_list_products_pagination(client, db_session):
    """Probar la paginación del listado de productos."""
    # Crear 15 productos de prueba
    for i in range(15):
        product = Product(
            nombre=f"Product {i}",
            precio=10.0 + i,
            stock=i
        )
        db_session.session.add(product)
    db_session.session.commit()
    
    # Probar primera página (10 productos por defecto)
    response = client.get("/api/productos")
    assert response.status_code == 200
    assert len(response.json["productos"]) == 10
    assert response.json["total"] == 15
    assert response.json["page"] == 1
    assert response.json["pages"] == 2
    
    # Probar segunda página
    response = client.get("/api/productos?page=2")
    assert response.status_code == 200
    assert len(response.json["productos"]) == 5