# API de Inventario

API REST profesional con pipeline completo de testing.

## Requisitos

- Python 3.9 o superior
- Poetry para gestión de dependencias

## Verificación de versiones

```bash
python --version  # Debe mostrar 3.9.x o superior
poetry --version  # Verificar instalación de Poetry
```

## Instalación

### Windows

```bash
# Instalar Poetry si no está instalado
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | python -

# Clonar e instalar proyecto
git clone https://github.com/usuario/api-inventario.git
cd api-inventario
poetry install
```

### macOS/Linux

```bash
# Instalar Poetry si no está instalado
curl -sSL https://install.python-poetry.org | python3 -

# Clonar e instalar proyecto
git clone https://github.com/usuario/api-inventario.git
cd api-inventario
poetry install
```

## Arranque de la API

```bash
# Usando make
make run

# Usando poetry directamente
poetry run flask --app src/inventario/app.py run

# Usando el módulo Python
poetry run python -m flask --app src/inventario/app.py run
```

La API estará disponible en http://localhost:5000

## Ejecución de Tests y Cobertura

```bash
# Ejecutar tests con pytest
make test
# o
poetry run pytest

# Generar y abrir reporte de cobertura HTML
make cov-html
```

El reporte de cobertura se genera en `htmlcov/index.html`

## Ejecución de Behave (BDD)

```bash
# Ejecutar escenarios y generar reporte HTML
make bdd
# o
poetry run behave -f html -o reports/behave_report.html
```

El reporte se genera en `reports/behave_report.html`

## Pruebas de Carga con Locust

```bash
# Iniciar Locust
make load
# o
poetry run locust -f locustfile.py --host=http://localhost:5000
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

## Estructura del Proyecto

```
api-inventario/
├── pyproject.toml         # Configuración Poetry y herramientas
├── requirements.txt       # Dependencias en formato pip
├── README.md             # Este archivo
├── Makefile             # Comandos de desarrollo
├── scripts/
│   └── pipeline.py      # Script alternativo al Makefile
├── src/inventario/
│   ├── __init__.py
│   ├── app.py          # Factory de aplicación Flask
│   ├── models.py       # Modelos SQLAlchemy
│   ├── routes.py       # Rutas de la API
│   ├── schemas.py      # Validaciones
│   └── db.py          # Helpers de base de datos
├── tests/
│   ├── conftest.py    # Fixtures pytest
│   ├── test_*.py      # Pruebas unitarias
├── features/
│   ├── inventario.feature     # Escenarios BDD
│   ├── environment.py         # Setup de Behave
│   └── steps/
│       └── inventario_steps.py
├── locustfile.py      # Pruebas de carga
└── .github/
    └── workflows/
        └── ci.yml     # Pipeline de CI
```

## Documentación Técnica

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
