"""Validaciones de los datos de entrada."""

def validate_product(data):
    """Validar datos de producto."""
    errors = []
    
    if "nombre" not in data or not data["nombre"].strip():
        errors.append("El nombre es requerido y no puede estar vacío")
    
    if "precio" not in data or not isinstance(data["precio"], (int, float)) or data["precio"] < 0:
        errors.append("El precio debe ser un número mayor o igual a 0")
    
    if "stock" not in data or not isinstance(data["stock"], int) or data["stock"] < 0:
        errors.append("El stock debe ser un número entero mayor o igual a 0")
    
    return errors

def validate_stock(data):
    """Validar datos de actualización de stock."""
    errors = []
    
    if "stock" not in data or not isinstance(data["stock"], int) or data["stock"] < 0:
        errors.append("El stock debe ser un número entero mayor o igual a 0")
    
    return errors