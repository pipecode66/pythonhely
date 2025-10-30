"""Pruebas de eliminación de productos."""

import json
from inventario.models import Product

def test_delete_existing_product(client, db_session):
    """Probar la eliminación de un producto existente."""
    # Crear producto de prueba
    product = Product(nombre="Test Product", precio=10.0, stock=5)
    db_session.session.add(product)
    db_session.session.commit()
    product_id = product.id
    
    response = client.delete(f"/api/productos/{product_id}")
    assert response.status_code == 204
    
    # Verificar que el producto fue eliminado
    deleted_product = Product.query.get(product_id)
    assert deleted_product is None

def test_delete_nonexistent_product(client, db_session):
    """Probar la eliminación de un producto inexistente."""
    response = client.delete("/api/productos/999")
    assert response.status_code == 404

def test_delete_and_verify_list(client, db_session):
    """Probar que el producto eliminado no aparece en el listado."""
    # Crear producto de prueba
    product = Product(nombre="Test Product", precio=10.0, stock=5)
    db_session.session.add(product)
    db_session.session.commit()
    product_id = product.id
    
    # Eliminar el producto
    response = client.delete(f"/api/productos/{product_id}")
    assert response.status_code == 204
    
    # Verificar que no aparece en el listado
    response = client.get("/api/productos")
    assert response.status_code == 200
    assert len(response.json["productos"]) == 0