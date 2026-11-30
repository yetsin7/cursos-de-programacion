# Etapa 09 — Programación Orientada a Objetos

> **Capítulo del libro:** [`09-poo`](../../../09-poo/)
> **Archivo de entrada:** `main.py` → `python main.py`

## ¿Qué cambió?

Antes un versículo era una tupla `("Juan", 3, 16)` más un texto aparte. Ahora es un **objeto**
`Versiculo` que sabe su referencia, su texto y cómo mostrarse. Hay tres clases nuevas:

| Clase | Archivo | Responsabilidad |
|---|---|---|
| `Versiculo` | `modelos.py` | Un versículo: datos + comportamiento |
| `Biblia` | `modelos.py` | La colección: obtener, buscar, listar |
| `Marcador` → `Favorito`, `Nota` | `marcadores.py` | Cosas que el usuario guarda |
| `ColeccionMarcadores` | `marcadores.py` | Guarda marcadores con acceso protegido |

Nuevo en el menú: **"Escribir una nota"** (opción 8) y **"Ver mis marcadores"** (6) que mezcla favoritos y notas.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Clase / objeto** | Molde / pieza creada con el molde | `Versiculo` / `Versiculo("Juan", 3, 16, ...)` |
| **`__init__`** | Constructor: prepara el objeto al crearlo | todas las clases |
| **`self`** | El propio objeto dentro de sus métodos | `self.texto` |
| **Atributo / método** | Dato guardado / función del objeto | `v.texto` / `v.contiene("amor")` |
| **`@property`** | Método que se usa como atributo | `v.referencia` |
| **`__str__` / `__repr__`** | Cómo se muestra para personas / programadores | `print(versiculo)` |
| **`__eq__` y `__hash__`** | Qué significa "dos objetos iguales" | comparar versículos |
| **`__len__`, `__iter__`** | La clase se comporta como una colección | `len(biblia)`, `for v in biblia` |
| **Encapsulamiento** | Proteger el estado interno (`_x`, `__x`) | `ColeccionMarcadores` |
| **Herencia** | Una clase hereda de otra (`class Favorito(Marcador)`) | `marcadores.py` |
| **`super()`** | Llama al método de la clase padre | `Nota.__init__` |
| **Polimorfismo** | Mismo mensaje, respuestas distintas por tipo | `marcador.descripcion()` |

## Para entenderlo de verdad

* **¿Cuándo usar una clase?** Cuando tienes **datos que viajan juntos** y **operaciones que
  solo tienen sentido con esos datos**. Una tupla `("Juan", 3, 16)` no sabe imprimirse bonito
  ni compararse; un `Versiculo` sí.
* **Herencia = "es un".** Un `Favorito` *es un* `Marcador`. Si la relación es "tiene un"
  (una `Biblia` *tiene* versículos), usa **composición**: guarda objetos dentro de otro. En la
  práctica, **prefiere composición** y usa herencia solo cuando el "es un" es claro.
* **Polimorfismo en acción:** en `main.py` el `for marcador in marcadores` no pregunta
  `if isinstance(...)`. Si mañana agregas la clase `Resaltado`, ese bucle **no cambia**.
* **`__eq__` implica `__hash__`:** si defines igualdad personalizada y quieres usar el objeto en
  sets o como clave de diccionario, define también `__hash__`.
* **Python no tiene privados "de verdad"**: `_x` es una convención, `__x` hace *name mangling*
  (renombra a `_Clase__x`). La idea es la **intención**: "esto es interno, no lo uses desde fuera".
* **`dataclasses`** (Etapa 14) eliminan casi todo el código repetitivo de clases como `Versiculo`.

## Practica

1. Agrega una clase `Resaltado(Marcador)` con un `color` y úsala sin tocar el bucle de `main.py`.
2. Agrega `__lt__` a `Versiculo` para poder usar `sorted(lista_de_versiculos)`.
3. ¿Qué pasa si quitas `__hash__` de `Versiculo`? Intenta crear `{versiculo}` y mira el error.

## ¿Qué agregamos en la Etapa 10?

**Archivos:** los marcadores se guardarán en disco (JSON) y podrás exportarlos a CSV,
para que **no se pierdan al cerrar el programa**.
