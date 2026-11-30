# =============================================================================
# ARCHIVO: verificar_etapas.py   (herramienta de MANTENIMIENTO, no es parte del curso)
# Comprueba que TODAS las etapas funcionan: ejecuta sus pruebas (etapas 13+) o una
# "prueba de humo" con entradas simuladas (etapas 01-12).
#
# Uso (desde proyecto-evolutivo, con las dependencias opcionales instaladas):
#       python _fuente/verificar_etapas.py            # todas
#       python _fuente/verificar_etapas.py 05 16      # solo algunas
# =============================================================================

import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ETAPAS = RAIZ / "etapas"

# Etapas 01-14: (archivo de entrada, texto que se teclea, texto que debe aparecer en la salida)
HUMO = {
    "01": ("biblia.py", "Ana\n", "Juan 3:16"),
    "02": ("biblia.py", "Ana\n25\n", "Progreso: 69.4%"),
    "03": ("biblia.py", "Ana\n1\n0\n", "Salmo 23"),
    "04": ("biblia.py", "Ana\n2\n7\n0\n", "día de reposo"),
    "05": ("biblia.py", "Ana\n5\nJuan\n3\n16\n4\n0\n", "★ Juan 3:16"),
    "06": ("biblia.py", "Ana\n2\njuan 3:16\n0\n", "Porque de tal manera"),
    "07": ("biblia.py", "Ana\n2\nhola\n0\n", "no parece una referencia"),
    "08": ("main.py", "Ana\n4\n0\n", "Versículo del día"),
    "09": ("main.py", "Ana\n7\nJuan 3:16\n6\n0\n", "★ Juan 3:16"),
    "10": ("main.py", "Ana\n7\nJuan 3:16\n0\n", "Dios te bendiga"),
    "11": ("main.py", "Ana\n10\n0\n", "Total de versículos"),
    "12": ("main.py", "Ana\n11\nn\n0\n", "Mini plan de lectura"),
    "13": ("-m biblia", "Ana\n7\nJuan 3:16\n6\n0\n", "★ Juan 3:16"),     # aún sin pruebas: humo
    "14": ("-m biblia", "Ana\n7\nJuan 3:16\n6\n0\n", "★ Juan 3:16"),
}


def verificar(carpeta: Path) -> tuple[bool, str]:
    numero = carpeta.name.split("_")[1]
    if numero in HUMO:
        archivo, entrada, esperado = HUMO[numero]
        r = subprocess.run([sys.executable, *archivo.split()], cwd=carpeta, input=entrada, capture_output=True, text=True, timeout=120)
        ok = r.returncode == 0 and esperado in r.stdout
        limpiar = carpeta / "datos_usuario"
        if limpiar.exists():
            import shutil
            shutil.rmtree(limpiar)
        return ok, (r.stderr or r.stdout)[-300:] if not ok else "humo ok"
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"], cwd=carpeta, capture_output=True, text=True, timeout=600)
    ok = r.returncode == 0
    return ok, r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-300:]


def main() -> int:
    filtro = set(sys.argv[1:])
    fallos = 0
    for carpeta in sorted(ETAPAS.glob("etapa_*")):
        if filtro and carpeta.name.split("_")[1] not in filtro:
            continue
        ok, detalle = verificar(carpeta)
        print(f"{'✔' if ok else '✘'} {carpeta.name:<40} {detalle}")
        fallos += not ok
    print("\nTodo bien." if not fallos else f"\n{fallos} etapa(s) con problemas.")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
