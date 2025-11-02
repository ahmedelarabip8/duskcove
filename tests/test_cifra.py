import pytest

from cifra import adivina_salto, atbash, cesar, frecuencias, vigenere


def test_cesar():
    assert cesar("hola", 3) == "krod"
    assert cesar("Hola, mundo!", 3) == "Krod, pxqgr!"


def test_cesar_deshace_con_el_salto_negativo():
    assert cesar(cesar("hola", 3), -3) == "hola"


def test_cesar_con_un_salto_que_no_es_entero():
    with pytest.raises(TypeError):
        cesar("hola", 1.5)


def test_vigenere():
    assert vigenere("hola", "clave") == "jzlv"


def test_vigenere_deshace_lo_cifrado():
    cifrado = vigenere("hola mundo", "clave")
    assert vigenere(cifrado, "clave", True) == "hola mundo"


def test_vigenere_clave_sin_letras():
    with pytest.raises(ValueError):
        vigenere("hola", "1234")


def test_atbash():
    assert atbash("hola") == "sloz"
    assert atbash("Hola!") == "Sloz!"


def test_atbash_es_su_propio_inverso():
    assert atbash(atbash("hola mundo")) == "hola mundo"


def test_frecuencias():
    assert frecuencias("aab") == {"a": 66.67, "b": 33.33}


def test_frecuencias_sin_letras():
    assert frecuencias("123 !?") == {}


def test_adivina_salto():
    claro = ("en un lugar de la mancha de cuyo nombre no quiero "
             "acordarme no ha mucho tiempo que vivia un hidalgo")
    for salto in (0, 1, 3, 7, 13, 25):
        assert adivina_salto(cesar(claro, salto)) == salto


def test_adivina_salto_no_sirve_para_vigenere():
    claro = ("en un lugar de la mancha de cuyo nombre no quiero "
             "acordarme no ha mucho tiempo que vivia un hidalgo")
    assert adivina_salto(vigenere(claro, "clave")) != 0


def test_adivina_salto_con_un_texto_corto():
    with pytest.raises(ValueError):
        adivina_salto("hola mundo")
