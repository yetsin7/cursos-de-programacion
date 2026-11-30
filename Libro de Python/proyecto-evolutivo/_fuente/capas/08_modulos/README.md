# Etapa 08 — Módulos: un programa en varios archivos

> **Capítulo del libro:** [`08-modulos`](../../../08-modulos/)
> **Archivo de entrada:** `main.py` → `python main.py`

## ¿Qué cambió?

El archivo `biblia.py` creció demasiado. Lo dividimos en **módulos**, cada uno con una responsabilidad:

```
main.py            ← punto de entrada: coordina
interfaz.py        ← pedir y mostrar información (menús, impresión)
consulta.py        ← lógica: parsear referencias y buscar
utilidades.py      ← funciones pequeñas de texto
errores.py         ← excepciones propias
datos_muestra.py   ← la mini-Biblia (los datos)
```

Además apareció una función nueva: el **versículo del día** (igual todo el día, distinto mañana).

## Conceptos explicados

| Concepto | Ejemplo | Explicación |
|---|---|---|
| **Módulo** | `utilidades.py` | Un archivo `.py` que otro puede importar |
| **`import x`** | `import random` | Usas `random.choice(...)` |
| **`from x import y`** | `from errores import BibliaError` | Usas `BibliaError` directo |
| **`import x as y`** | `import utilidades as util` | Alias corto |
| **Biblioteca estándar** | `random`, `datetime` | Módulos que **ya vienen con Python** |
| **`__name__ == "__main__"`** | final de `main.py` | Solo corre `main()` si ejecutas **este** archivo |
| **Responsabilidad única** | un módulo = un propósito | Facilita encontrar, probar y cambiar código |
| **Dependencias en un solo sentido** | `main` → `consulta` → `utilidades` | Evita ciclos de importación |

## Para entenderlo de verdad

* **¿Cómo encuentra Python un módulo?** Busca en la carpeta del script y luego en las carpetas
  de instalación. Por eso funciona `import utilidades` si ejecutas `python main.py` desde esta carpeta.
* **Import circular:** si `a.py` importa `b.py` y `b.py` importa `a.py`, Python falla. La solución
  es diseñar para que las dependencias fluyan en una sola dirección (como aquí: `utilidades`
  no importa a nadie; `main` importa a todos).
* **`from x import *` es mala idea:** no sabes qué nombres entran ni de dónde vienen.
* **El "versículo del día" es determinista:** no usa `random`, sino la fecha: `hoy % cantidad`.
  Así todos los usuarios ven el mismo versículo el mismo día. ¡El `%` de la Etapa 02 en acción!
* Cambiar la mini-Biblia por una base de datos real solo requerirá modificar `datos_muestra.py`/`consulta.py`;
  `main.py` e `interfaz.py` ni se enteran. **Ese es el beneficio de separar.**

## Practica

1. Crea `estadisticas.py` con una función que cuente los versículos de `BIBLIA` y úsala en `main.py`.
2. Ejecuta `python -c "import utilidades; print(utilidades.__file__)"` y observa qué imprime.
3. Intenta importar `main` desde otro archivo: ¿por qué **no** se ejecuta el menú? (pista: `__name__`).

## ¿Qué agregamos en la Etapa 09?

**Programación Orientada a Objetos:** en vez de tuplas `("Juan", 3, 16)`, tendremos
objetos `Versiculo` y `Biblia` con datos **y** comportamiento juntos.
