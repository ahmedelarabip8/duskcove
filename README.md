# duskcove

![tests](https://github.com/ahmedelarabip8/duskcove/actions/workflows/tests.yml/badge.svg)

Cifrados clasicos: cesar, vigenere, atbash y analisis de frecuencia.

## Uso

```python
from cifra import adivina_salto, cesar

cesar("hola", 3)                       # "krod"
adivina_salto(cesar(texto_largo, 7))   # 7
```

## Estructura

```
cifra.py  modulo principal
tests/    tests con pytest
docs/     notas de diseno
```

## API

| funcion | que devuelve |
| --- | --- |
| `cesar(texto, salto)` | el texto con cada letra corrida ese numero de sitios |
| `vigenere(texto, clave, descifrar)` | el texto cifrado, o descifrado si se pide, con esa clave |
| `atbash(texto)` | el texto con cada letra cambiada por su simetrica |
| `frecuencias(texto)` | el porcentaje que ocupa cada letra del texto |
| `adivina_salto(texto)` | el salto de cesar mas probable del texto en castellano |

## Medir

El banco de pruebas vive en `bench/` y se lanza como modulo, siempre desde la raiz del repo:

```
python -m bench.medir
```
