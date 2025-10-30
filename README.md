# API de Gestión de Inventario

API REST desarrollada como proyecto académico para la gestión de inventario, implementada con Flask, SQLAlchemy y Poetry. Este proyecto fue desarrollado como parte del curso de Desarrollo de Software.

![Versión Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)
![Versión Flask](https://img.shields.io/badge/flask-2.3.3-green.svg)
![Cobertura de Pruebas](https://img.shields.io/badge/coverage-85%25%2B-green.svg)
![Licencia](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Características

- ✨ API REST completa para gestión de inventario
- 🔒 Validación de entradas y manejo de errores
- 📝 Migraciones automáticas de base de datos
- 📊 Soporte de paginación
- 🧪 Suite completa de pruebas (Pruebas Unitarias + BDD)
- 🚀 Pruebas de carga con Locust
- 📈 Integración continua con GitHub Actions

## 🛠️ Requisitos

- Python 3.9 or higher
- Poetry (Dependency Management)

## 🚀 Inicio Rápido

1. **Clonar el repositorio**
```bash
git clone https://github.com/pipecode66/pythonhely.git
cd pythonhely
```

2. **Instalar dependencias**
```bash
poetry install
```

3. **Ejecutar el servidor de desarrollo**
```bash
poetry run flask --app src/inventario/app.py run
```

La API estará disponible en `http://localhost:5000`

## 🔨 Comandos de Desarrollo

### Ejecutar Pruebas
```bash
# Ejecutar pruebas unitarias con cobertura
poetry run pytest

# Generar reporte de cobertura
poetry run pytest --cov-report=html

# Ejecutar pruebas BDD
poetry run behave

# Ejecutar pruebas de carga
poetry run locust -f locustfile.py --host=http://localhost:5000
```

### Calidad del Código
```bash
# Formatear código
poetry run black .

# Ejecutar analizador de código
poetry run flake8
```

## 🔄 Endpoints de la API

- `GET /api/health` - Verificar estado de la API
- `GET /api/productos` - Listar productos (con paginación)
- `POST /api/productos` - Crear producto
- `PUT /api/productos/<id>/stock` - Actualizar stock del producto
- `DELETE /api/productos/<id>` - Eliminar producto

### Ejemplo de Petición

```bash
# Create a new product
curl -X POST http://localhost:5000/api/productos \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Product Test",
    "precio": 100.50,
    "stock": 10
  }'
```

Acceder a http://localhost:8089 para la interfaz web.

Parámetros recomendados:

- Number of users: 50
- Spawn rate: 2
- Time limit: 5m (300 segundos)

Para exportar estadísticas:

1. Ejecutar la prueba de carga
2. Clic en "Download Data" en el menú superior
3. Seleccionar "Download Report"

## Comandos del Makefile

- `make install`: Instalar dependencias
- `make run`: Arrancar servidor Flask
- `make test`: Ejecutar pytest con cobertura
- `make cov-html`: Generar y abrir reporte de cobertura
- `make bdd`: Ejecutar Behave y generar reporte
- `make load`: Iniciar Locust
- `make export-req`: Exportar requirements.txt
- `make all`: Pipeline completo (install → test → bdd)

Alternativa sin Make: usar `python scripts/pipeline.py`

## 📊 Estructura del Proyecto

```
.
├── src/
│   └── inventario/
│       ├── __init__.py
│       ├── app.py          # Factory de aplicación Flask
│       ├── models.py       # Modelos SQLAlchemy
│       ├── routes.py       # Rutas de la API
│       └── schemas.py      # Esquemas de validación
├── tests/
│   ├── conftest.py        # Fixtures de pytest
│   └── test_*.py          # Pruebas unitarias
├── features/
│   ├── *.feature          # Escenarios BDD
│   └── steps/             # Definición de pasos BDD
├── scripts/
│   └── pipeline.py        # Script de pipeline CI
├── docs/
│   └── tecnico.md         # Documentación técnica
├── pyproject.toml         # Configuración de Poetry
├── Makefile              # Comandos de desarrollo
└── README.md
```

## 🧪 Estrategia de Pruebas

- **Pruebas Unitarias**: Cubren componentes individuales
- **Pruebas BDD**: Cubren escenarios de usuario
- **Pruebas de Carga**: Verifican el rendimiento
- **Cobertura**: Mínimo requerido 85%

## 📈 Métricas de Rendimiento

- RPS Objetivo: 15-20 peticiones/segundo
- Latencia P95: <500ms
- Tasa de Error: <1%

## 👥 Contribuir

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📚 Documentation

For detailed technical documentation, please refer to [docs/tecnico.md](docs/tecnico.md).

## 🎯 Próximas Funcionalidades

- [ ] Agregar autenticación y autorización
- [ ] Implementar categorías de productos
- [ ] Agregar funcionalidad de búsqueda
- [ ] Agregar exportación a CSV/Excel
- [ ] Implementar caché
- [ ] Agregar documentación Swagger/OpenAPI

## ℹ️ Sobre el Proyecto

Este proyecto fue desarrollado como parte de un trabajo académico en la asignatura de Desarrollo de Software. Representa una implementación práctica de los conceptos aprendidos en clase, incluyendo:

- Desarrollo de APIs REST
- Patrones de diseño en Python
- Testing y calidad de código
- Integración continua
- Documentación técnica

El código ha sido desarrollado siguiendo las mejores prácticas de la industria y los estándares de código limpio.

La documentación técnica detallada se encuentra en `docs/tecnico.md`. A continuación, un resumen de los aspectos más importantes:

### Arquitectura Flask

- **App Factory**: Patrón de diseño que permite configuración flexible y testing aislado
- **Blueprints**: Organización modular de rutas bajo `/api`
- **SQLAlchemy**: ORM con modelo `Product` y timestamps automáticos
- **Validación**: Sistema de validación extensible con mensajes descriptivos
- **Paginación**: Implementada con Flask-Paginate y metadatos completos

### CI/CD (GitHub Actions)

- **Matriz de Python**: Pruebas en versiones 3.9 a 3.12
- **Flujo de trabajo**:
  1. Setup de Python y Poetry
  2. Instalación de dependencias
  3. Tests y verificación de cobertura (>85%)
  4. Pruebas BDD con Behave
  5. Generación y almacenamiento de reportes
- **Políticas**: Tests completos, cobertura mínima, BDD sin fallos

### Análisis de Métricas

- **Rendimiento**:

  - RPS objetivo: 15-20 requests/segundo
  - Latencia p95: <500ms
  - Error rate: <1%

- **Recursos**:

  - CPU: <70% uso sostenido
  - Memoria: <80% heap
  - Conexiones DB: <80% pool

- **Patrones identificados**:
  1. Ratio lectura/escritura: 10:9
  2. Updates concentrados en stock
  3. Deletes poco frecuentes

Para más detalles sobre la arquitectura, configuración y métricas, consultar la documentación completa en `docs/tecnico.md`.

## Exportar requirements.txt

Para proyectos que no usan Poetry:

```bash
poetry export -f requirements.txt -o requirements.txt --without-hashes
```
