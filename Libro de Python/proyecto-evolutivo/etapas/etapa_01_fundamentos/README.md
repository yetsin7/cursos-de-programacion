# Etapa 01 — Fundamentos: nace "Mi Biblia en Python"

> **Capítulo del libro:** [`01-fundamentos`](../../../01-fundamentos/)
> **Archivo del programa:** `biblia.py` (un solo archivo)

## ¿Qué hace el programa en esta etapa?

Saluda, pregunta tu nombre y muestra un versículo (Juan 3:16).
Es muy sencillo a propósito: **todo programa grande empezó así**.

```
python biblia.py
```

## Conceptos explicados

| Concepto | Qué es | Dónde está en `biblia.py` |
|---|---|---|
| **Variable** | Un nombre que guarda un valor | `libro = "Juan"` |
| **`str`** | Texto (siempre entre comillas) | `texto`, `libro` |
| **`int`** | Número entero | `capitulo = 3` |
| **`print()`** | Muestra información en pantalla | secciones 2, 4 y 5 |
| **`input()`** | Pide datos al usuario; **siempre devuelve `str`** | `nombre_usuario` |
| **f-string** | Texto con variables dentro: `f"Hola {nombre}"` | sección 4 |
| **`type()`** | Dice el tipo de un valor | sección 5 |

## Para entenderlo de verdad

* **Una variable no es una caja con etiqueta fija**: es una *etiqueta* que apunta a un valor.
  Si escribes `capitulo = 4`, la etiqueta `capitulo` ahora apunta al valor 4.
* **`input()` siempre entrega texto.** Si el usuario escribe `3`, recibes `"3"` (texto), no `3` (número).
  Esto causa errores muy comunes; en la Etapa 07 aprenderemos a manejarlos.
* **Las comillas importan:** `"3"` es texto, `3` es número. No se pueden sumar entre sí.

## Practica (5 minutos)

1. Cambia `libro`, `capitulo`, `versiculo` y `texto` para mostrar tu versículo favorito.
2. Agrega una variable `fecha = "hoy"` y muéstrala con una f-string.
3. Pregunta con `input()` el libro favorito y muéstralo.

## ¿Qué agregamos en la Etapa 02?

Los **operadores**: haremos cálculos y comparaciones (progreso de lectura, validaciones).
