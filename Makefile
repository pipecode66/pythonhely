# Variables globales
PYTHON = poetry run python
PYTEST = poetry run pytest
BEHAVE = poetry run behave
LOCUST = poetry run locust
FLASK = poetry run flask

# Instalación
.PHONY: install
install:
	poetry install

# Exportar requirements
.PHONY: export-req
export-req:
	poetry export -f requirements.txt -o requirements.txt --without-hashes

# Ejecutar servidor Flask
.PHONY: run
run:
	FLASK_APP=src/inventario/app.py $(FLASK) run

# Ejecutar tests
.PHONY: test
test:
	$(PYTEST)

# Generar y abrir reporte de cobertura HTML
.PHONY: cov-html
cov-html:
	$(PYTEST) --cov-report=html
	@echo "Reporte generado en htmlcov/index.html"
	@# Abrir según sistema operativo
	@if [ "$(OS)" = "Windows_NT" ]; then \
		start htmlcov/index.html; \
	else \
		python -m webbrowser htmlcov/index.html; \
	fi

# Ejecutar pruebas BDD con Behave
.PHONY: bdd
bdd:
	@mkdir -p reports
	$(BEHAVE) -f html -o reports/behave_report.html

# Ejecutar pruebas de carga con Locust
.PHONY: load
load:
	$(LOCUST) -f locustfile.py --host=http://localhost:5000

# Target principal: instalar, tests y BDD
.PHONY: all
all: install test bdd
	@echo "Pipeline completo!"