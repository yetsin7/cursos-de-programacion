# Etapa 18 — Automatización: el programa trabaja por ti

> **Capítulo del libro:** [`18-automatizacion`](../../../18-automatizacion/)
> **Ejecutar:** `python -m biblia` → opciones **13** (exportar) y **14** (respaldar)

## ¿Qué cambió?

Nuevo módulo `biblia/automatizacion.py` con cuatro tareas:

| Tarea | Función | Resultado |
|---|---|---|
| **Exportar a Markdown** | `exportar_capitulo`, `exportar_libro` | `exportaciones/juan/juan_003.md` |
| **Respaldar datos** | `respaldar_datos`, `limpiar_respaldos_viejos` | `respaldos/respaldo_20261129_153000.zip` |
| **Programar tareas** | `segundos_hasta`, `ejecutar_cada_dia` | "ejecuta esto todos los días a las 07:00" |
| **Preparar un correo** | `preparar_correo`, `guardar_borrador` | `borrador.eml` con el versículo |

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **`pathlib` avanzado** | `mkdir(parents=True)`, `glob`, `rglob`, `unlink`, `write_text` | todo el módulo |
| **`zipfile`** | Crear archivos `.zip` | `respaldar_datos` |
| **`datetime` y `timedelta`** | Fechas, horas y sumas de tiempo | `segundos_hasta` |
| **Formato de fecha** | `f"{datetime.now():%Y%m%d_%H%M%S}"` | nombre del respaldo |
| **`time.sleep`** | Pausar el programa | `ejecutar_cada_dia` |
| **Funciones como argumentos** | `tarea: Callable[[], None]` | `ejecutar_cada_dia` |
| **`EmailMessage`** | Construir correos (asunto, destino, cuerpo) | `preparar_correo` |
| **`smtplib`** | Enviar correos (explicado en comentarios; requiere credenciales) | `preparar_correo` |
| **Nombres de archivo seguros** | Evitar espacios y símbolos | `_nombre_seguro` |

## Para entenderlo de verdad

* **Separar "calcular" de "escribir"**: `capitulo_a_markdown` solo **devuelve texto** (función pura, fácil de
  probar); `exportar_capitulo` es la que toca el disco. Probamos la primera sin archivos y la segunda con `tmp_path`.
* **Inyectar el "ahora":** `segundos_hasta(hora, ahora=None)` acepta la hora actual como parámetro. En las pruebas le
  pasamos una hora **inventada** y el resultado es predecible; en la vida real usa `datetime.now()`. Sin este truco,
  probar código que depende del reloj es casi imposible.
* **Nunca escribas contraseñas en el código.** Para enviar correos usa **contraseñas de aplicación** y variables de
  entorno (lo practicamos en la Etapa 28). Por eso aquí solo *preparamos* el correo.
* **Para producción**, programar tareas con un bucle `while` + `sleep` es didáctico; lo normal es usar `cron`
  (Linux/Mac), el *Programador de tareas* (Windows) o librerías como `schedule` / `APScheduler`.
* **Idempotencia:** exportar dos veces el mismo capítulo da el mismo archivo (se sobrescribe). Las tareas
  automáticas deben poder repetirse sin causar daño.

## Practica

1. Exporta *Judas* completo y abre los `.md` con un visor de Markdown.
2. Agrega una función `exportar_favoritos()` que cree un único `favoritos.md`.
3. Prueba `ejecutar_cada_dia` con `veces=1` y una hora 1 minuto en el futuro para verla funcionar.

## ¿Qué agregamos en la Etapa 19?

**APIs REST:** el programa se convertirá en **servidor** (pequeña API JSON) y construiremos un
**cliente** que la consume.
