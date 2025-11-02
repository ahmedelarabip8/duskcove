"""Mide el coste de adivinar el salto de un texto largo."""
import time

from cifra import adivina_salto, cesar

TEXTO = ("en un lugar de la mancha de cuyo nombre no quiero acordarme "
         "no ha mucho tiempo que vivia un hidalgo de los de lanza en "
         "astillero adarga antigua rocin flaco y galgo corredor ") * 40


def main():
    cifrado = cesar(TEXTO, 11)
    ini = time.perf_counter()
    for _ in range(200):
        adivina_salto(cifrado)
    tarda = time.perf_counter() - ini
    print("%d letras, 200 vueltas: %.3f s" % (len(TEXTO), tarda))


if __name__ == "__main__":
    main()
