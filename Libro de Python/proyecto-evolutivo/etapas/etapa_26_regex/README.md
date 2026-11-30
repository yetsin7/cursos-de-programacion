# Etapa 26 — Expresiones regulares: entender texto de verdad

> **Capítulo del libro:** [`26-regex`](../../../26-regex/)
> **Prueba rápida:** `python -m biblia leer "Jn3.16-18"` · `python -m biblia buscar amor --exacta`

## ¿Qué cambió?

Cerramos dos "deudas" que dejamos a propósito:

| Deuda | Etapa | Solución en la 26 |
|---|---|---|
| Parser de referencias con `partition` que no entendía rangos | 6 | **Una regex** con grupos con nombre (`referencias.analizar`) |
| Limpieza de marcas Strong con ~15 líneas de bucles | 16 | **Una línea**: `re.sub(r"<S>\d+</S>", "", texto)` |

Ahora el programa entiende `Juan 3:16`, `jn3.16`, `Juan 3:16-18`, `1Co 13`, `Cantares de Salomón 2:1`…
y la búsqueda puede ser **por palabra completa** (`amor` sí, `clamor` y `amorreo` no).

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Expresión regular** | Patrón que describe un tipo de texto | `_PATRON` |
| **`re.compile`** | Prepara la regex una vez y la reutiliza | `referencias.py` |
| **`re.VERBOSE`** | Regex en varias líneas, con comentarios | `_PATRON` |
| **Cuantificadores** | `?` opcional · `+` uno o más · `*` cero o más · `{1,3}` rango | `\d{1,3}` |
| **Clases de caracteres** | `\d` dígito · `\s` espacio · `[:.,]` uno de estos · `[^\W\d_]` letras | `_PATRON` |
| **Grupos con nombre** | `(?P<capitulo>\d{1,3})` → `m["capitulo"]` | `analizar()` |
| **Grupo sin captura** | `(?:…)` agrupa sin guardar | libro y rango |
| **Cuantificador perezoso** | `*?` toma lo mínimo posible | nombre del libro |
| **`\b`** | Límite de palabra | `patron_palabra()` |
| **`re.escape`** | Neutraliza caracteres especiales de lo que escribe el usuario | `patron_palabra()` |
| **`re.sub`** | Reemplazar lo que coincide con el patrón | `quitar_marcas_strong()` |
| **`match` vs. `search`** | `match` desde el inicio; `search` en cualquier parte | `analizar` / `cli` |
| **Pruebas parametrizadas** | Una tabla de casos (válidos e inválidos) | `test_referencias.py` |

## Para entenderlo de verdad

* **Lee la regex como una frase:** *"inicio, espacios opcionales, **libro** (un número opcional y una o más
  palabras), espacios opcionales, **capítulo** (1 a 3 dígitos), y **opcionalmente** un separador seguido del
  **versículo** y, quizá, `-` y otro número, espacios opcionales, fin."*
* **`re.VERBOSE` es una buena práctica:** una regex en una sola línea (`^\s*((?:[1-3]\s?)?[^\W\d_]+...`) es ilegible
  a los 10 minutos de escribirla. Con comentarios, cualquiera la mantiene.
* **Las regex no son para todo.** Sirven para **patrones** (referencias, correos, fechas). No intentes analizar
  HTML con regex (usa BeautifulSoup, Etapa 17) ni JSON (usa `json`).
* **Prueba los casos malos tanto como los buenos.** `"Juan 1234"` (¿4 dígitos?) y `"Juan 3:16-"` están en la
  tabla de **inválidos**. Las regex fallan en los bordes: una buena tabla de casos es tu red de seguridad.
* **`re.escape` es seguridad:** si el usuario busca `a.b(` y lo pegas en una regex sin escapar, `.` coincidiría con
  *cualquier* carácter y `(` rompería el patrón con un error.
* **Reutilizamos el diseño:** `consulta.parsear_referencia` (Etapa 6) mantiene **la misma firma**, pero por dentro
  usa la regex. El menú y las pruebas anteriores **no cambiaron**.

## Practica

1. Agrega soporte para varios rangos: `Juan 3:16,18` (pista: grupo `(?:,\d{1,3})*`).
2. Usa `re.findall(r"\b[A-ZÁÉÍÓÚ]\w+", versiculo.texto)` para extraer palabras que empiezan con mayúscula (nombres propios).
3. Prueba tu regex en https://regex101.com (elige el sabor *Python*): muestra qué captura cada grupo.

## ¿Qué agregamos en la Etapa 27?

**Concurrencia:** hilos, procesos y `asyncio` para hacer varias cosas a la vez (y descubrir
cuándo **sí** ayuda y cuándo no).
