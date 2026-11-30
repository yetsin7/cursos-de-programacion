# Etapa 15 — Testing: pruebas que cuidan tu programa

> **Capítulo del libro:** [`15-testing`](../../../15-testing/)
> **Ejecutar el programa:** `python -m biblia`
> **Ejecutar las pruebas:** con pytest (todas): `pip install pytest && python -m pytest -v` · solo las de unittest: `python -m unittest tests.test_utilidades -v`

## ¿Qué cambió?

Se agregó la carpeta `tests/` con **pruebas automáticas** para todas las partes importantes.
También nació una función nueva, `Biblia.rango()` (`Juan 3:16-18`), desarrollada con **TDD**:
primero se escribieron las pruebas (fallaban) y después el código (hasta que pasaron).

```
tests/
├── test_utilidades.py       estilo unittest (incluido en Python)
├── test_consulta.py         estilo pytest + parametrize
├── test_modelos.py          pytest + fixtures + TDD
└── test_almacenamiento.py   archivos temporales (tmp_path)
```

## Conceptos explicados

| Concepto | Qué es |
|---|---|
| **Prueba unitaria** | Verifica UNA pieza pequeña (una función) de forma aislada |
| **`assert`** | "Afirmo que esto es verdad"; si no, la prueba falla |
| **`unittest`** | Framework incluido en Python: clases `TestCase` y métodos `assertEqual`… |
| **`pytest`** | Framework externo, más simple: funciones y `assert` directo |
| **Patrón AAA** | *Arrange* (preparar) · *Act* (ejecutar) · *Assert* (verificar) |
| **Fixture** | Datos/objetos de preparación reutilizables (`@pytest.fixture`) |
| **`parametrize`** | La misma prueba con muchos datos |
| **`pytest.raises`** | Verifica que un error **sí** se lance |
| **`tmp_path`** | Carpeta temporal para no tocar datos reales |
| **TDD** | Escribir la prueba **primero**: rojo → verde → refactorizar |

## Para entenderlo de verdad

* **Las pruebas son una red de seguridad.** Sin ellas, cada cambio da miedo ("¿rompí algo?"). Con ellas
  puedes **refactorizar** (como hicimos en la Etapa 14) con confianza.
* **Una buena prueba:** es rápida, no depende de internet ni de tus datos reales, prueba **una** cosa
  y su nombre dice qué (`test_archivo_danado_no_rompe_y_se_respalda`).
* **Prueba también los casos malos:** entradas vacías, errores, límites. Ahí viven los bugs.
  `test_favorito_duplicado_no_se_agrega` existe porque **ese bug apareció de verdad** al construir este
  proyecto: una prueba que nace de un error real evita que vuelva.
* **Cobertura ≠ calidad:** que una línea "se ejecute" en una prueba no significa que esté bien probada.
* **El camino de menor sorpresa:** la Etapa 4 insistía en que `return` ≠ `print`. Aquí se ve por qué:
  es **imposible** probar una función que solo imprime; una que **devuelve** el valor se prueba con un `assert`.

## Practica

1. Rompe a propósito `normalizar` (por ejemplo quita `.lower()`) y ejecuta las pruebas: mira cuáles fallan.
2. Con TDD: escribe primero una prueba para `Biblia.versiculos_de("Juan")` que verifique 3 resultados.
3. Mide la cobertura: `pip install pytest-cov` y `python -m pytest --cov=biblia`.

## ¿Qué agregamos en la Etapa 16?

**Bases de datos:** reemplazamos la mini-Biblia por la **Biblia real completa** (31,103 versículos)
guardada en SQLite. Nuestras pruebas nos avisarán si rompemos algo en el cambio.
