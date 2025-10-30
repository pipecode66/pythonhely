# Documentación Técnica

## Arquitectura Flask

### App Factory

La aplicación utiliza el patrón Factory a través de `create_app()`, que permite:

- Configuración flexible según el entorno
- Testing aislado con configuración específica
- Extensiones de Flask (SQLAlchemy, etc.) inicializadas correctamente

### Blueprints

La API está organizada usando blueprints:

- `/api` blueprint con todas las rutas REST
- Manejo centralizado de errores (400/404/422)
- Respuestas JSON consistentes

### Modelos

El modelo `Product` utiliza SQLAlchemy con:

- Campos tipados y restricciones a nivel DB
- Timestamps automáticos (created_at/updated_at)
- Métodos helpers (to_dict para serialización)

### Validación

Sistema de validación simple pero efectivo:

- Funciones específicas por operación
- Validación de tipos y rangos de valores
- Mensajes de error descriptivos
- Fácilmente extensible a frameworks como Pydantic

### Paginación

Implementada con Flask-Paginate:

- Parámetros page y per_page
- Metadatos completos (total, pages)
- Defaults sensatos (10 items/página)

## Testing

### Fixtures pytest

- `app`: Aplicación Flask configurada para testing
- `client`: Cliente HTTP para requests
- `db_session`: Sesión SQLite en memoria limpia por test

### Cobertura

Meta mínima: 85% cobertura de código
Alcance:

- Rutas y validaciones
- Modelos y serialización
- Manejo de errores
- Edge cases

### BDD con Behave

Escenarios clave:

1. Crear producto (happy path)
2. Listar con paginación
3. Actualizar stock (válido)
4. Actualizar stock (inválido)
5. Eliminar y verificar

Cada escenario:

- Steps claros y atómicos
- Verificaciones explícitas
- Limpieza de estado

## Pruebas de Carga (Locust)

### Diseño

- Mix realista de operaciones:

  - GET (10): Listar productos
  - POST (5): Crear productos
  - PUT (3): Actualizar stock
  - DELETE (1): Eliminar productos

- Tiempos de espera:
  - between(1, 3) segundos
  - Simula comportamiento humano

### Parámetros Sugeridos

- 50 usuarios
- Spawn rate: 2/seg
- Duración: 5 minutos

### Métricas Clave

Esperadas:

- RPS: 15-20/sec
- Latencia p95: <500ms
- Error rate: <1%

## CI/CD

### GitHub Actions

- Matriz Python 3.9-3.12
- Pasos clave:
  1. Setup Python + Poetry
  2. Instalar dependencias
  3. Tests + cobertura
  4. BDD
  5. Artefactos (reportes)

### Políticas

- Cobertura mínima: 85%
- Todos los tests deben pasar
- Escenarios BDD completos
- Artifacts preservados

## Métricas y Monitoreo

### RPS (Requests per Second)

- Target: 15-20 RPS sostenidos
- Picos tolerados: hasta 30 RPS
- Alertar si <10 RPS en prod

### Latencia

- p50: <100ms
- p95: <500ms
- p99: <1000ms

### Error Rate

- Target: <1%
- Alertar si >2%
- Critical si >5%

### Recursos

- CPU: <70% sustained
- Memory: <80% heap
- DB connections: <80% pool

## Análisis

### Patrones Identificados

1. Más lecturas que escrituras (10:9 ratio)
2. Updates concentrados en stock
3. Deletes poco frecuentes

### Optimizaciones Posibles

1. Caching de listados
2. Índices en búsquedas frecuentes
3. Bulk operations para stock

### Escalabilidad

- Horizontal via API stateless
- Cache distribuido si necesario
- DB sharding por ID ranges
