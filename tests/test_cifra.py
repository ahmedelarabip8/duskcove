import pytest

from cifra import cesar


def test_cesar():
    assert cesar("hola", 3) == "krod"
    assert cesar("Hola, mundo!", 3) == "Krod, pxqgr!"


def test_cesar_deshace_con_el_salto_negativo():
    assert cesar(cesar("hola", 3), -3) == "hola"


def test_cesar_con_un_salto_que_no_es_entero():
    with pytest.raises(TypeError):
        cesar("hola", 1.5)
