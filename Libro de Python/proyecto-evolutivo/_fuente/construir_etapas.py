# =============================================================================
# ARCHIVO: construir_etapas.py
# TEMA: Generador de las etapas del proyecto evolutivo
# =============================================================================
#
# ¿Para qué sirve este script?
#   Solo es útil para quien MANTIENE el libro (no para quien lo estudia).
#
# El proyecto evolutivo tiene muchas etapas y cada una es una copia COMPLETA
# y ejecutable del programa. Escribir 33 copias a mano sería repetir muchísimo
# y, además, un arreglo habría que hacerlo 33 veces.
#
# Solución: en la carpeta `_fuente/capas/` guardamos SOLO lo que cambia en
# cada etapa (una "capa"), y este script apila las capas una sobre otra:
#
#     etapa_03 = capa_01 + capa_02 + capa_03
#
# Reglas de cada capa (carpeta `NN_nombre`):
#   - Los archivos de la capa se copian a la etapa; si ya existían, se reemplazan.
#   - `README.md` de la capa NO se acumula: es la explicación de ESA etapa.
#   - `_borrar.txt` (opcional) lista archivos que la etapa elimina (uno por línea).
#
# Uso (desde la carpeta proyecto-evolutivo):
#     python _fuente/construir_etapas.py
# =============================================================================

import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent          # proyecto-evolutivo/
CAPAS = RAIZ / "_fuente" / "capas"
ETAPAS = RAIZ / "etapas"


def copiar_capa(capa: Path, destino: Path) -> None:
    """Copia los archivos de una capa sobre la carpeta destino (sobrescribiendo)."""
    for origen in sorted(capa.rglob("*")):
        if origen.is_dir() or origen.name in ("_borrar.txt", "README.md"):
            continue
        if "__pycache__" in origen.parts or origen.suffix == ".pyc":
            continue
        ruta = destino / origen.relative_to(capa)
        ruta.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(origen, ruta)


def aplicar_borrados(capa: Path, destino: Path) -> None:
    """Elimina los archivos que esta capa declara en `_borrar.txt`."""
    lista = capa / "_borrar.txt"
    if not lista.exists():
        return
    for linea in lista.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        objetivo = destino / linea
        if objetivo.is_dir():
            shutil.rmtree(objetivo)
        elif objetivo.exists():
            objetivo.unlink()


def main() -> None:
    if ETAPAS.exists():
        shutil.rmtree(ETAPAS)
    ETAPAS.mkdir()

    capas = sorted(c for c in CAPAS.iterdir() if c.is_dir())
    acumulado = ETAPAS / "_acumulado"          # carpeta de trabajo temporal
    acumulado.mkdir()

    for capa in capas:
        aplicar_borrados(capa, acumulado)
        copiar_capa(capa, acumulado)

        destino = ETAPAS / f"etapa_{capa.name}"
        shutil.copytree(acumulado, destino)
        readme = capa / "README.md"
        if readme.exists():
            shutil.copy2(readme, destino / "README.md")
        print(f"✔ {destino.name}")

    shutil.rmtree(acumulado)
    print(f"\n{len(capas)} etapas generadas en {ETAPAS}")


if __name__ == "__main__":
    main()
