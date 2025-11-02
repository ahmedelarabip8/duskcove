"""Cifrados clasicos y el analisis de frecuencia que los rompe."""

from __future__ import annotations

__all__ = ["adivina_salto", "atbash", "cesar", "frecuencias", "vigenere"]


ABC = "abcdefghijklmnopqrstuvwxyz"

FRECUENCIA_ES = {"e": 13.7, "a": 12.5, "o": 8.7, "s": 8.0, "r": 6.9,
                 "n": 6.7, "i": 6.2, "d": 5.9, "l": 5.0, "c": 4.7,
                 "t": 4.6, "u": 3.9, "m": 3.2, "p": 2.5, "b": 1.4,
                 "g": 1.0, "v": 1.0, "y": 0.9, "q": 0.9, "h": 0.7,
                 "f": 0.7, "z": 0.5, "j": 0.4, "x": 0.2, "w": 0.02,
                 "k": 0.01}


def cesar(texto: str, salto: int) -> str:
    """Corre cada letra el salto pedido y deja el resto tal cual."""
    if not isinstance(salto, int):
        raise TypeError("salto debe ser int")
    salida = []
    for c in texto:
        if c.lower() in ABC:
            movida = ABC[(ABC.index(c.lower()) + salto) % 26]
            salida.append(movida.upper() if c.isupper() else movida)
        else:
            salida.append(c)
    return "".join(salida)


def vigenere(texto: str, clave: str, descifrar: bool = False) -> str:
    """Cifra con la clave repetida letra a letra, saltandose lo demas."""
    if not [c for c in clave.lower() if c in ABC]:
        raise ValueError("la clave necesita al menos una letra")
    letras = [c for c in clave.lower() if c in ABC]
    salida, i = [], 0
    for c in texto:
        if c.lower() in ABC:
            salto = ABC.index(letras[i % len(letras)])
            salida.append(cesar(c, -salto if descifrar else salto))
            i += 1
        else:
            salida.append(c)
    return "".join(salida)


def atbash(texto: str) -> str:
    """Cambia cada letra por la que ocupa el sitio simetrico."""
    salida = []
    for c in texto:
        if c.lower() in ABC:
            vuelta = ABC[25 - ABC.index(c.lower())]
            salida.append(vuelta.upper() if c.isupper() else vuelta)
        else:
            salida.append(c)
    return "".join(salida)


def frecuencias(texto):
    """Reparto en porcentaje de las letras del texto, sin acentos."""
    letras = [c for c in texto.lower() if c in ABC]
    if not letras:
        return {}
    cuenta = {}
    for c in letras:
        cuenta[c] = cuenta.get(c, 0) + 1
    return {c: round(n * 100.0 / len(letras), 2)
            for c, n in sorted(cuenta.items())}


def adivina_salto(texto: str) -> int:
    """Prueba los 26 saltos y se queda con el mas parecido al castellano."""
    if len([c for c in texto.lower() if c in ABC]) < 20:
        raise ValueError("hacen falta 20 letras para adivinar el salto")
    reparto = frecuencias(texto)
    mejor, mejor_error = 0, None
    for salto in range(26):
        error = 0.0
        for c, pct in reparto.items():
            vuelta = ABC[(ABC.index(c) - salto) % 26]
            error += (pct - FRECUENCIA_ES[vuelta]) ** 2
        if mejor_error is None or error < mejor_error:
            mejor, mejor_error = salto, error
    return mejor
