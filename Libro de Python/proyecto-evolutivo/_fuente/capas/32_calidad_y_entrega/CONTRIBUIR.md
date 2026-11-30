# Cómo colaborar

1. Crea tu entorno: `make instalar` (o los comandos del Makefile a mano).
2. Haz un cambio **pequeño** en una rama: `git switch -c mi-mejora`.
3. Escribe o ajusta una **prueba** que falle sin tu cambio.
4. Antes de subir: `make estilo` y `make prueba` deben pasar.
5. Abre un *pull request*: CI repetirá las pruebas en Python 3.11, 3.12 y 3.13.
