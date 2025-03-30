# duskcove

Cifrados clasicos: cesar, vigenere, atbash y analisis de frecuencia.

## Uso

```python
from cifra import adivina_salto, cesar

cesar("hola", 3)                       # "krod"
adivina_salto(cesar(texto_largo, 7))   # 7
```
