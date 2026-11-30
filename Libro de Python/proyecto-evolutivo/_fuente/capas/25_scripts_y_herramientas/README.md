# Etapa 25 — Scripts y herramientas: una CLI profesional

> **Capítulo del libro:** [`25-scripts-y-herramientas`](../../../25-scripts-y-herramientas/)
> **Prueba rápida:** `python -m biblia leer "Juan 3:16"` · `python -m biblia --ayuda`

## ¿Qué cambió?

El programa se puede usar **sin menú**, como cualquier herramienta de terminal:

```bash
python -m biblia leer "Juan 3:16"
python -m biblia leer "Salmos 23"            # capítulo completo
python -m biblia buscar esperanza --max 5
python -m biblia --json dia                  # salida en JSON para otros programas
python -m biblia favorito "Filipenses 4:13"
python -m biblia                             # sin argumentos: el menú de siempre
```
Nuevo módulo `biblia/cli.py`; `__main__.py` ahora delega en él.

## Conceptos explicados

| Concepto | Qué es | Dónde |
|---|---|---|
| **`argparse`** | Lee argumentos de la terminal y genera la ayuda | `crear_parser()` |
| **Argumentos posicionales vs. opciones** | `referencia` (obligatorio) vs. `--max 5` (opcional) | `leer`, `buscar` |
| **Subcomandos** | `biblia leer`, `biblia buscar`… como `git commit` | `add_subparsers` |
| **`type=int`, `default=`, `action="store_true"`** | Convertir, valores por defecto y banderas | `--max`, `--json` |
| **Códigos de salida** | `0` = éxito, `1` = error del programa, `2` = uso incorrecto | `main()` |
| **`sys.exit()`** | Entrega el código al sistema operativo | `__main__.py` |
| **`stdout` vs. `stderr`** | Resultados vs. mensajes de error (se pueden redirigir por separado) | `print(..., file=sys.stderr)` |
| **Salida legible por máquinas** | `--json` | `_mostrar()` |
| **`[project.scripts]`** | Crea el comando `biblia` al instalar el proyecto | `pyproject.toml` |
| **`capsys`** | Capturar lo impreso en las pruebas | `test_cli.py` |

## Para entenderlo de verdad

* **`main(argv)` recibe los argumentos como parámetro.** Por eso se prueba sin abrir una terminal:
  `cli.main(["leer", "Juan 3:16"])`. Una función que lee `sys.argv` directamente sería casi imposible de probar.
* **stdout vs. stderr importa:** `biblia buscar amor > resultados.txt` guarda **solo** los resultados; los errores
  siguen apareciendo en pantalla. Mezclarlos arruina los *pipes* (`biblia buscar amor | grep Juan`).
* **Los códigos de salida son el "idioma" entre programas.** Un script de respaldo puede hacer
  `biblia favorito "X" && echo "ok"`. Un `return 0` para todo sería mentirle al sistema.
* **Interfaces para personas y para máquinas:** el texto bonito es para personas; `--json` es para otros programas.
  Una buena herramienta ofrece ambos.
* **Menú y CLI comparten la misma lógica** (`consulta`, `almacenamiento`). Por eso añadir esta "tercera
  cara" (después del menú, la web y la API) costó ~100 líneas.

## Practica

1. Ejecuta `python -m biblia leer "Narnia 1:1"; echo $?` y observa el código de salida (en Windows: `echo %errorlevel%`).
2. Agrega el subcomando `exportar` que llame a `automatizacion.exportar_capitulo`.
3. Prueba `python -m biblia buscar amor --json | python -m json.tool` (otro programa leyendo nuestra salida).

## ¿Qué agregamos en la Etapa 26?

**Expresiones regulares:** reemplazaremos el parser de referencias "a mano" y la limpieza de marcas Strong
por **regex**, y aceptaremos formatos como `Juan 3:16-18`, `1Co 13` y `Jn3.16`.
