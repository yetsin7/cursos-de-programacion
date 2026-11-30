# Atajos: `make prueba`, `make estilo`, etc. (en Windows usa directamente los comandos de cada línea)
.PHONY: instalar prueba estilo arreglar docker

instalar:           ## crea el entorno e instala
	python -m venv .venv && .venv/bin/pip install -e ".[dev]" ruff

prueba:             ## ejecuta las pruebas
	pytest -q

estilo:             ## revisa errores y estilo
	ruff check .

arreglar:           ## corrige solo lo que ruff puede arreglar
	ruff check . --fix

docker:             ## construye la imagen
	docker build -t mi-biblia .
