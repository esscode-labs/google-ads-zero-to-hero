# Laboratorio 6: Revisa un anuncio adaptable de búsqueda

Lección 6 del curso «Anuncios de búsqueda de cero a experto». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-06/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `rsa_lint.py` y lee los doce códigos.
2. Rellena `rsa_lint(rsa, facts)`: cuenta los elementos, mide las longitudes y busca afirmaciones prohibidas y precios que no estén en `facts`.
3. Solo palabras completas: `bestseller` no debe activar BANNED_CLAIM.
4. Ejecuta `python -m checks lab-06`.

## Resultado esperado

La comprobación muestra `PASS lab-06`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-06
```

La respuesta de referencia está en `solutions/lab-06-rsa-lint/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
