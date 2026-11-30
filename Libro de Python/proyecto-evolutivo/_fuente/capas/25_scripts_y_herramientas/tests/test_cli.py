# =============================================================================
# PROYECTO EVOLUTIVO · ETAPA 25 — Scripts y herramientas
# ARCHIVO: tests/test_cli.py
# Probamos la CLI llamando a main([...]) y capturando lo impreso con `capsys`.
# =============================================================================

import json

import pytest

from biblia import cli


def test_leer_versiculo(capsys):
    assert cli.main(["leer", "Juan 3:16"]) == 0
    assert "amó Dios al mundo" in capsys.readouterr().out


def test_leer_capitulo_completo(capsys):
    assert cli.main(["leer", "Judas 1"]) == 0
    assert "Judas 1:1" in capsys.readouterr().out


def test_salida_json_es_valida(capsys):
    cli.main(["--json", "leer", "Juan 3:16"])
    datos = json.loads(capsys.readouterr().out)
    assert datos[0]["referencia"] == "Juan 3:16"


def test_buscar_respeta_max(capsys):
    cli.main(["buscar", "pastor", "--max", "2"])
    assert "mostrando 2" in capsys.readouterr().out


def test_error_devuelve_codigo_1_y_escribe_en_stderr(capsys):
    assert cli.main(["leer", "Narnia 1:1"]) == 1
    captura = capsys.readouterr()
    assert "Error:" in captura.err and captura.out == ""


def test_argumentos_invalidos_terminan_con_codigo_2():
    with pytest.raises(SystemExit) as salida:            # argparse sale con código 2
        cli.main(["buscar"])                              # falta la palabra
    assert salida.value.code == 2


def test_version(capsys):
    with pytest.raises(SystemExit):
        cli.main(["--version"])
    assert "biblia 0." in capsys.readouterr().out
