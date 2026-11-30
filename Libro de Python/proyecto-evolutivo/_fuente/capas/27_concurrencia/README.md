# Etapa 27 — Concurrencia: hilos, procesos y asyncio

> **Capítulo del libro:** [`27-concurrencia`](../../../27-concurrencia/)
> **Ejecutar:** `python -m biblia` → opción **18** (compara las 3 estrategias con datos reales)

## ¿Qué cambió?

Nuevo módulo `biblia/paralelo.py` con **la misma tarea** (contar una palabra en los 66 libros) hecha de cuatro
maneras, y la opción **18** que las **mide**. Verás que ninguna estrategia es "la mejor": **depende del tipo de trabajo**.

| Estrategia | Ideal para | Cómo |
|---|---|---|
| **Secuencial** | Tareas pequeñas; es la más simple | un `for` |
| **Hilos** (`ThreadPoolExecutor`) | Esperas de I/O (disco, red, BD) | varios hilos, un GIL |
| **Procesos** (`ProcessPoolExecutor`) | Cálculo pesado (CPU) | varios Python independientes |
| **`asyncio`** | Miles de esperas de red | un hilo, tareas cooperativas |

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Concurrencia vs. paralelismo** | Gestionar varias tareas vs. ejecutarlas literalmente a la vez | todo el capítulo |
| **Trabajo I/O vs. CPU** | Esperar vs. calcular | tabla de arriba |
| **GIL** | Un solo hilo ejecuta Python a la vez | comentarios del módulo |
| **`ThreadPoolExecutor.map`** | Repartir tareas entre hilos, conservando el orden | `con_hilos` |
| **`ProcessPoolExecutor`** | Lo mismo con procesos | `con_procesos` |
| **`if __name__ == "__main__"`** | **Obligatorio** con procesos (evita que se relancen sin fin) | `__main__.py` |
| **`async` / `await`** | Funciones que pueden "pausarse" mientras esperan | `descargar_todo` |
| **`asyncio.gather`** | Lanzar muchas corutinas y esperar a todas | `descargar_todo` |
| **`asyncio.Semaphore`** | Limitar cuántas tareas corren a la vez | `_descargar_simulada` |
| **Serialización (pickle)** | Los datos viajan entre procesos convertidos en bytes | costo de `con_procesos` |

## Para entenderlo de verdad

* **No siempre es más rápido.** Prueba la opción 18: con una tarea corta, `secuencial` puede **ganarle** a los
  procesos, porque **arrancar procesos cuesta** (cientos de milisegundos). La concurrencia paga cuando hay
  **mucho** trabajo o **mucha** espera. *Mide antes de optimizar.*
* **El truco del GIL:** si tu tarea **calcula** (aquí: aplicar regex a miles de textos), los hilos no ayudan
  porque comparten el GIL; los procesos sí, porque cada uno tiene el suyo. Si tu tarea **espera** (descargar,
  consultar una BD remota), los hilos y `asyncio` brillan: mientras uno espera, otro trabaja.
* **Un cocinero con muchos hornos (asyncio):** un solo cocinero (hilo) pone 50 pasteles al horno y mientras
  se hornean (`await`) atiende otros. No hay 50 cocineros; hay **buena organización de la espera**.
  Por eso 50 descargas de 0.1 s tardan ~0.5 s y no 5 s.
* **Condiciones de carrera:** si dos hilos modifican el mismo dato sin coordinarse, el resultado es impredecible.
  Aquí evitamos el problema **no compartiendo estado**: cada tarea devuelve su resultado y se junta al final.
  Y SQLite: una **conexión por hilo** (lo arreglamos en la Etapa 19; ahora se paga el beneficio).
* **El `if __name__ == "__main__"` no es adorno.** En macOS y Windows, los procesos hijos **reimportan** el
  programa. Sin esa guarda, cada hijo intentaría iniciar el programa completo. Es el error clásico de multiprocessing.
* **Las pruebas verifican corrección, no tiempos:** los tiempos cambian con cada máquina y harían las pruebas
  intermitentes. Probamos que las 3 estrategias den **el mismo resultado**.

## Practica

1. Ejecuta la opción 18 con `Dios` y con `Jehová`. ¿Cambia el ganador?
2. Cambia `trabajadores=4` por `1` y por `8`. ¿Qué pasa con los tiempos?
3. Reemplaza `asyncio.sleep` por una descarga real con `httpx.AsyncClient` (opcional: `pip install httpx`).

## ¿Qué agregamos en la Etapa 28?

**Logging y configuración:** reemplazamos los `print` de diagnóstico por **logs** con niveles y archivos,
y movemos las opciones a un archivo de **configuración** y variables de entorno.
