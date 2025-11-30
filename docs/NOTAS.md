# Notas de diseno

El salto de cesar se toma modulo 26, asi que un salto de 29 es el
de 3 y uno negativo descifra. Las mayusculas se conservan mirando isupper()
sobre el caracter original, y lo que no es letra ascii pasa intacto:
espacios, signos y digitos.

La clave de vigenere se limpia de todo lo que no sea letra y se
recorre con un contador aparte, que solo avanza cuando ciframos una letra.
Asi "hola mundo" y "holamundo" dan las mismas letras cifradas, que es lo que
se espera del cifrado clasico.

adivina_salto() prueba los 26 saltos y mide la distancia al
reparto de letras del castellano con la suma de cuadrados. Con menos de
veinte letras manda el ruido y devolveria cualquier cosa, asi que en ese caso
levanta ValueError en vez de mentir.
