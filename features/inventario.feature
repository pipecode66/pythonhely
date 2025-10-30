# language: es

Característica: API de inventario
  Como administrador del sistema
  Quiero gestionar el inventario de productos
  Para mantener un control adecuado del stock

  Escenario: Crear producto exitosamente
    Cuando creo un nuevo producto con nombre "Producto Test", precio 100.50 y stock 10
    Entonces recibo un código de estado 201
    Y el producto es creado correctamente
    Y el producto aparece en la lista de productos

  Escenario: Listar productos con paginación
    Dado que existen 15 productos en el sistema
    Cuando solicito la lista de productos
    Entonces recibo un código de estado 200
    Y recibo 10 productos en la primera página
    Y el total de productos es 15
    Y el número total de páginas es 2

  Escenario: Actualizar stock a un valor válido
    Dado que existe un producto con stock inicial 5
    Cuando actualizo el stock a 20
    Entonces recibo un código de estado 200
    Y el stock del producto es actualizado a 20

  Escenario: Intentar actualizar stock con valor inválido
    Dado que existe un producto con stock inicial 5
    Cuando intento actualizar el stock a -10
    Entonces recibo un código de estado 400
    Y el stock del producto permanece en 5

  Escenario: Eliminar producto y verificar que no existe
    Dado que existe un producto en el sistema
    Cuando elimino el producto
    Entonces recibo un código de estado 204
    Y al intentar obtener el producto recibo un 404