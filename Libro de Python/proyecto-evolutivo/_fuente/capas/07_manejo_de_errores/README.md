# Etapa 07 — Manejo de errores: un programa a prueba de tropiezos

> **Capítulo del libro:** [`07-manejo-de-errores`](../../../07-manejo-de-errores/)
> **Archivo del programa:** `biblia.py`

## ¿Qué cambió?

Prueba escribir `hola` donde se pide una referencia, o `Hebreos 99:99`: antes el programa
se caía o respondía confuso; ahora **explica el problema y sigue funcionando**.

## Conceptos explicados

| Concepto | Qué hace | Dónde |
|---|---|---|
| **Excepción** | Un aviso de error que interrumpe el flujo normal | todo el archivo |
| **`try` / `except`** | "Intenta esto; si falla con tal error, haz esto otro" | `main()`, `pedir_entero()` |
| **`else`** | Se ejecuta solo si el `try` **no** falló | `main()` |
| **`finally`** | Se ejecuta **siempre** (con o sin error) | `main()` |
| **`raise`** | Lanza un error a propósito | `parsear_referencia()` |
| **Excepción propia** | `class X(Exception)` con nombre significativo | `ReferenciaInvalida` |
| **Jerarquía** | Atrapar el error "padre" cubre a los "hijos" | `except BibliaError` |
| **`raise ... from None`** | Oculta el error técnico original | `buscar_versiculo()` |
| **Validación con bucle** | Repetir la pregunta hasta que el dato sirva | `pedir_entero()` |

## Para entenderlo de verdad

* **Hay dos estrategias:** *prevenir* (comprobar antes con `if`) y *reaccionar* (`try/except`).
  En Python se prefiere a menudo **pedir perdón antes que permiso** (EAFP): intenta y atrapa el error.
  Aquí: `int(texto)` + `except ValueError` es mejor que intentar adivinar con `isdigit()` todos los casos
  (¿y los negativos? ¿y los espacios?).
* **Nunca escribas `except:` vacío ni `except Exception: pass`.** Esconde errores reales y hace imposible
  depurar. Atrapa el error **más específico** que sepas manejar.
* **¿Por qué una excepción propia?** `VersiculoNoEncontrado` dice *qué pasó* en el idioma del
  problema. Y como hereda de `BibliaError`, una sola línea `except BibliaError` atrapa todos los nuestros.
* **Los errores no son malos:** son información. Un programa maduro los **nombra, los lanza donde
  ocurren y los atiende donde puede resolverlos**. Cambiamos "devolver `None`" por `raise` porque
  un `None` ignorado causa errores raros *más tarde*; una excepción falla *en el acto y con mensaje*.

## Practica

1. Agrega `ReferenciaInvalida` para el caso `"Juan 0:16"` (capítulo 0 no existe).
2. Usa `pedir_entero` para una nueva opción "Ir al versículo número N del capítulo".
3. En `main()`, imprime en `finally` cuántas opciones se han ejecutado.

## ¿Qué agregamos en la Etapa 08?

**Módulos:** el archivo ya pasa de 250 líneas. Lo dividiremos en varios archivos
(`datos`, `utilidades`, `main`) y aprenderemos a importar código.
