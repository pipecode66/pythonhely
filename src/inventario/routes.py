"""Rutas de la API."""

from flask import Blueprint, jsonify, request, current_app
from flask_paginate import Pagination
from .models import Product, db
from .schemas import validate_product, validate_stock

api_bp = Blueprint("api", __name__, url_prefix="/api")

@api_bp.route("/health")
def health_check():
    """Verificar el estado de la API."""
    return jsonify({"status": "ok"}), 200

@api_bp.route("/productos", methods=["POST"])
def create_product():
    """Crear un nuevo producto."""
    data = request.get_json()
    
    errors = validate_product(data)
    if errors:
        return jsonify({"errors": errors}), 400
    
    product = Product(
        nombre=data["nombre"],
        precio=data["precio"],
        stock=data["stock"]
    )
    
    try:
        db.session.add(product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Error interno al crear el producto"}), 422
    
    return jsonify(product.to_dict()), 201

@api_bp.route("/productos")
def list_products():
    """Listar productos con paginación."""
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)
    
    products = Product.query.paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )
    
    return jsonify({
        "productos": [p.to_dict() for p in products.items],
        "total": products.total,
        "page": page,
        "per_page": per_page,
        "pages": products.pages
    }), 200

@api_bp.route("/productos/<int:id>/stock", methods=["PUT"])
def update_stock(id):
    """Actualizar el stock de un producto."""
    product = Product.query.get_or_404(id)
    data = request.get_json()
    
    errors = validate_stock(data)
    if errors:
        return jsonify({"errors": errors}), 400
    
    try:
        product.stock = data["stock"]
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Error interno al actualizar el stock"}), 422
    
    return jsonify(product.to_dict()), 200

@api_bp.route("/productos/<int:id>", methods=["DELETE"])
def delete_product(id):
    """Eliminar un producto."""
    product = Product.query.get_or_404(id)
    
    try:
        db.session.delete(product)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Error interno al eliminar el producto"}), 422
    
    return "", 204

@api_bp.errorhandler(404)
def not_found(e):
    """Manejar errores 404."""
    return jsonify({"error": "Recurso no encontrado"}), 404

@api_bp.errorhandler(400)
def bad_request(e):
    """Manejar errores 400."""
    return jsonify({"error": "Solicitud inválida"}), 400

@api_bp.errorhandler(422)
def unprocessable_entity(e):
    """Manejar errores 422."""
    return jsonify({"error": "Error de validación"}), 422