# Laboratorio 5: Palabras clave frente a negativas

Lección 5 del curso «Anuncios de búsqueda de cero a experto». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-05/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `keyword_match.py` y lee las reglas de concordancia del curso (exacta, de frase, amplia).
2. Escribe una función auxiliar que diga si una frase coincide con un término y etiqueta cada término como blocked, matched o unmatched.
3. Busca los conflictos: palabras clave que tus propias negativas bloquearían.
4. Ejecuta `python -m checks lab-05`.

## Resultado esperado

La comprobación muestra `PASS lab-05`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-05
```

La respuesta de referencia está en `solutions/lab-05-keywords-negatives/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
