# Notas de diseno

El salto de cesar se toma modulo 26, asi que un salto de 29 es el
de 3 y uno negativo descifra. Las mayusculas se conservan mirando isupper()
sobre el caracter original, y lo que no es letra ascii pasa intacto:
espacios, signos y digitos.
