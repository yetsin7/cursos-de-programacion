# Capítulo 02 — Operadores

Los operadores son los símbolos que le dicen a Python qué operación realizar
con los valores. Sin ellos no podrías hacer ningún cálculo ni tomar ninguna
decisión en tu programa.

---

## Tipos de operadores en Python

| Tipo | Ejemplos | Para qué sirve |
|---|---|---|
| **Aritméticos** | `+`, `-`, `*`, `/`, `**`, `//`, `%` | Hacer cálculos matemáticos |
| **De comparación** | `==`, `!=`, `>`, `<`, `>=`, `<=` | Comparar dos valores |
| **Lógicos** | `and`, `or`, `not` | Combinar condiciones |
| **De asignación** | `=`, `+=`, `-=`, `*=` | Asignar o actualizar variables |

---

## ¿Por qué importan los operadores de comparación y lógicos?

Porque en el capítulo siguiente (`03-control-de-flujo`) aprenderás a tomar
decisiones en tus programas usando `if`. Para decidir algo, necesitas comparar:

```python
if edad >= 18:
    print("Eres mayor de edad")
```

El `>=` es un operador de comparación. Sin entenderlos no podrás hacer
condiciones. Por eso los vemos aquí, antes.

---

## Archivos de este capítulo

| Archivo | Qué aprenderás |
|---|---|
| `01_aritmeticos.py` | Suma, resta, multiplicación, división y más |
| `02_comparacion.py` | Comparar valores y obtener True/False |
| `03_logicos.py` | and, or, not — combinar condiciones |
| `04_asignacion.py` | Atajos para actualizar variables |

---

> ✅ Cuando termines, pasa a `03-control-de-flujo/`

<!-- proyecto-evolutivo -->
---

## 🌱 Este concepto en un programa real

En el [**proyecto evolutivo**](../proyecto-evolutivo/README.md) construimos *Mi Biblia en Python* paso a paso.
Lo que aprendiste en este capítulo se aplica en la **[Etapa 02](../proyecto-evolutivo/etapas/etapa_02_operadores/README.md)**:
verás estos conceptos funcionando dentro de un programa que ya hace algo útil, con la explicación de **por qué** se usan así.
