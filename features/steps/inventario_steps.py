"""Steps para las pruebas de Behave."""

import json
from behave import given, when, then
import requests
from inventario.app import create_app, db
from inventario.models import Product

BASE_URL = "http://localhost:5000/api"

@given('que existen {num:d} productos en el sistema')
def step_impl(context, num):
    """Crear productos de prueba."""
    with context.app.app_context():
        for i in range(num):
            product = Product(
                nombre=f"Producto {i+1}",
                precio=10.0 + i,
                stock=i+1
            )
            db.session.add(product)
        db.session.commit()

@given('que existe un producto con stock inicial {stock:d}')
def step_impl(context, stock):
    """Crear un producto con stock específico."""
    with context.app.app_context():
        product = Product(
            nombre="Producto Test",
            precio=100.50,
            stock=stock
        )
        db.session.add(product)
        db.session.commit()
        context.product_id = product.id

@given('que existe un producto en el sistema')
def step_impl(context):
    """Crear un producto base."""
    with context.app.app_context():
        product = Product(
            nombre="Producto Test",
            precio=100.50,
            stock=10
        )
        db.session.add(product)
        db.session.commit()
        context.product_id = product.id

@when('creo un nuevo producto con nombre "{nombre}", precio {precio:f} y stock {stock:d}')
def step_impl(context, nombre, precio, stock):
    """Crear un nuevo producto via API."""
    data = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }
    context.response = context.client.post(
        "/api/productos",
        data=json.dumps(data),
        content_type="application/json"
    )
    context.data = context.response.json if context.response.status_code == 201 else None

@when('solicito la lista de productos')
def step_impl(context):
    """Obtener lista de productos."""
    context.response = context.client.get("/api/productos")
    if context.response.status_code == 200:
        context.data = context.response.json

@when('actualizo el stock a {stock:d}')
def step_impl(context, stock):
    """Actualizar stock de producto."""
    data = {"stock": stock}
    context.response = context.client.put(
        f"/api/productos/{context.product_id}/stock",
        data=json.dumps(data),
        content_type="application/json"
    )
    if context.response.status_code == 200:
        context.data = context.response.json

@when('intento actualizar el stock a {stock:d}')
def step_impl(context, stock):
    """Intentar actualizar stock con valor inválido."""
    data = {"stock": stock}
    context.response = context.client.put(
        f"/api/productos/{context.product_id}/stock",
        data=json.dumps(data),
        content_type="application/json"
    )

@when('elimino el producto')
def step_impl(context):
    """Eliminar un producto."""
    context.response = context.client.delete(f"/api/productos/{context.product_id}")

@then('recibo un código de estado {status:d}')
def step_impl(context, status):
    """Verificar código de estado."""
    assert context.response.status_code == status

@then('el producto es creado correctamente')
def step_impl(context):
    """Verificar creación de producto."""
    assert context.data is not None
    assert "id" in context.data
    assert context.data["nombre"] == "Producto Test"
    assert context.data["precio"] == 100.50
    assert context.data["stock"] == 10

@then('el producto aparece en la lista de productos')
def step_impl(context):
    """Verificar que el producto aparece en el listado."""
    response = context.client.get("/api/productos")
    assert response.status_code == 200
    products = response.json["productos"]
    assert any(p["id"] == context.data["id"] for p in products)

@then('recibo {num:d} productos en la primera página')
def step_impl(context, num):
    """Verificar cantidad de productos en primera página."""
    assert len(context.data["productos"]) == num

@then('el total de productos es {total:d}')
def step_impl(context, total):
    """Verificar total de productos."""
    assert context.data["total"] == total

@then('el número total de páginas es {pages:d}')
def step_impl(context, pages):
    """Verificar número de páginas."""
    assert context.data["pages"] == pages

@then('el stock del producto es actualizado a {stock:d}')
def step_impl(context, stock):
    """Verificar actualización de stock."""
    assert context.data["stock"] == stock

@then('el stock del producto permanece en {stock:d}')
def step_impl(context, stock):
    """Verificar que el stock no cambió."""
    response = context.client.get(f"/api/productos/{context.product_id}")
    assert response.status_code == 200
    assert response.json["stock"] == stock

@then('al intentar obtener el producto recibo un 404')
def step_impl(context):
    """Verificar que el producto no existe."""
    response = context.client.get(f"/api/productos/{context.product_id}")
    assert response.status_code == 404