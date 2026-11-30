# =============================================================================
# Dockerfile: empaqueta el programa y lo que necesita en una "imagen" que corre igual en cualquier lado.
#   docker build -t mi-biblia .
#   docker run --rm -v "$PWD/datos:/datos:ro" -e BIBLIA_BD=/datos/biblia_rv60.sqlite3 mi-biblia leer "Juan 3:16"
# =============================================================================
FROM python:3.12-slim

# Buenas prácticas: no escribir .pyc, mostrar logs sin buffer, y NO correr como root.
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
RUN useradd --create-home biblia
WORKDIR /app

# Primero lo que cambia POCO: Docker lo cachea y las construcciones siguientes son más rápidas.
COPY pyproject.toml ./
COPY biblia ./biblia
RUN pip install --no-cache-dir .

USER biblia
ENTRYPOINT ["biblia"]
CMD ["--ayuda"]
