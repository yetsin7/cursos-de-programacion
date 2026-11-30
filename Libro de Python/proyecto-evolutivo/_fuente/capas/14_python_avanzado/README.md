# Etapa 14 — Python avanzado: type hints, dataclasses y más

> **Capítulo del libro:** [`14-python-avanzado`](../../../14-python-avanzado/)
> **Cómo ejecutarlo:** `python -m biblia`

## ¿Qué cambió?

El comportamiento es el mismo, pero el **código es más claro y más seguro**:

| Antes (Etapa 09) | Ahora (Etapa 14) |
|---|---|
| `Versiculo` con `__init__`, `__repr__`, `__eq__`, `__hash__` escritos a mano (~30 líneas) | `@dataclass(frozen=True)` hace todo eso solo |
| Funciones sin información de tipos | **Type hints**: `def obtener(self, libro: str, capitulo: int) -> Versiculo` |
| `normalizar` recalculaba siempre | `@lru_cache` recuerda resultados |
| `buscar_perezoso` devolvía todo | `islice` limita sin crear listas |

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Type hints** | Anotaciones que **documentan** qué tipo espera/devuelve cada función | todo `modelos.py`, `utilidades.py` |
| **`dataclass`** | Genera `__init__`, `__repr__`, `__eq__` desde los campos | `Versiculo` |
| **`frozen=True`** | Objeto inmutable (y hashable) | `Versiculo` |
| **`field(compare=False)`** | Excluye un campo de la igualdad | `texto` |
| **`X \| None`**, `list[str]`, `tuple[str, int, int]` | Tipos compuestos y opcionales | firmas de funciones |
| **`functools.lru_cache`** | Memoización: cachea resultados de funciones puras | `normalizar` |
| **`itertools.islice`** | Toma los primeros N de un iterable sin materializarlo | `buscar_perezoso` |
| **`yield from`** | Delega la entrega de valores a otro iterable | `buscar_perezoso` |
| **Context manager** (`@contextmanager`, `with`) | Código "entrar/salir" garantizado | `medir()` |
| **`from __future__ import annotations`** | Permite referenciar clases definidas más abajo en los hints | `modelos.py` |

## Para entenderlo de verdad

* **Los type hints NO se verifican al ejecutar.** Python los ignora. Sirven para **personas y
  herramientas**: tu editor autocompleta mejor y `mypy` (o Pyright) detecta errores *antes* de ejecutar.
  Piensa en ellos como documentación que una máquina puede revisar.
* **¿Cuándo es buena una dataclass?** Cuando la clase es principalmente **datos**. Si tiene mucha
  lógica y estado cambiante, una clase normal puede ser más clara.
* **`lru_cache` solo es seguro con funciones "puras"**: misma entrada → misma salida y sin efectos
  secundarios. `normalizar("Génesis")` siempre devuelve `"genesis"`: perfecta. Una función que lee
  la hora o un archivo **no** debe cachearse.
* **Un `with` es try/finally elegante.** `medir()` imprime el tiempo aunque el bloque falle, gracias
  al `finally` antes del `yield`.
* **Generadores encadenados = tuberías perezosas:** `coincidencias` (generador) → `islice` (limita) →
  `yield from`. Nada se calcula hasta que alguien pide el siguiente valor.

## Practica

1. Prueba `Versiculo("Juan", 3, 16, "x") == Versiculo("Juan", 3, 16, "otro")` y explica el resultado.
2. Intenta modificar un versículo: `v.texto = "nuevo"`. ¿Qué error obtienes y por qué?
3. Mira `normalizar.cache_info()` después de usar el buscador.

## ¿Qué agregamos en la Etapa 15?

**Testing:** escribiremos pruebas automáticas (`unittest` y `pytest`) para estar seguros de que
el programa funciona... y de que **sigue funcionando** cuando lo cambiemos.
