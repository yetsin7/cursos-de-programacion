# Etapa 17 — Web scraping: leer información de páginas web

> **Capítulo del libro:** [`17-web-scraping`](../../../17-web-scraping/)
> **Instalar:** `pip install -r requirements.txt` · **Ejecutar:** `python -m biblia` → opción **12**

## ¿Qué cambió?

Nuevo módulo `biblia/importador.py` y la opción **12 – Devocional del día**: el programa lee una página
HTML (`datos_ejemplo/devocional.html`), **extrae** el título, la fecha, la cita, el versículo, las
reflexiones y las etiquetas, y **cruza la cita con la Biblia real** para mostrar el texto oficial.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **Web scraping** | Extraer datos de páginas web con un programa | `importador.py` |
| **HTML** | El lenguaje de las páginas: *etiquetas* anidadas (`<article>`, `<p class="x">`) | `devocional.html` |
| **BeautifulSoup** | Convierte HTML en un árbol por el que puedes navegar | `analizar()` |
| **Selectores CSS** | `"article#hoy"`, `"p.reflexion"`, `"ul.etiquetas li"` para encontrar elementos | `select_one`, `select` |
| **`requests`** | Descargar páginas: `requests.get(url, timeout=...)` | `descargar()` |
| **`raise_for_status()`** | Convierte códigos HTTP de error (404, 500) en excepciones | `descargar()` |
| **Timeout** | Tiempo máximo de espera de una petición | `timeout=10` |
| **`dataclass` con `field(default_factory=list)`** | Valores por defecto mutables **seguros** | `Devocional` |
| **`pytest.importorskip`** | Omite pruebas si falta una librería | `test_importador.py` |

## Para entenderlo de verdad

* **Un scraper es frágil por naturaleza:** si el sitio cambia su HTML, tu código deja de funcionar.
  Por eso `analizar()` **verifica** cada paso y lanza `ImportadorError` con un mensaje claro
  ("¿cambió la página?") en lugar de un `AttributeError` críptico.
* **Separa "descargar" de "analizar".** `analizar(html)` recibe **texto**; así se prueba con un HTML
  guardado, sin internet. `descargar(url)` es una función aparte. Esta separación es el truco para
  tener scrapers testeables.
* **Ética y legalidad:** revisa `robots.txt` y los términos de uso, identifícate con un `User-Agent`, no
  sobrecargues el servidor. Si el sitio ofrece una **API** (Etapa 19), úsala: es lo correcto.
* **`field(default_factory=list)`**: nunca uses `reflexiones: list = []` como valor por defecto: **todas** las
  instancias compartirían la misma lista. `default_factory` crea una lista nueva por cada objeto.
* **Integración:** el scraper devuelve solo la *cita*; el texto del versículo lo trae **nuestra base de
  datos**. Combinar fuentes es el uso más útil del scraping.

## Practica

1. Cambia la clase `reflexion` en el HTML y mira cómo falla `analizar` (y qué mensaje da).
2. Agrega un campo `autor` al HTML y a `Devocional`.
3. Usa `descargar("https://example.com")` y `analizar` solo para imprimir el `<h1>` de esa página.

## ¿Qué agregamos en la Etapa 18?

**Automatización:** exportaremos capítulos a archivos Markdown, organizaremos carpetas y
programaremos tareas para que el programa trabaje por ti.
