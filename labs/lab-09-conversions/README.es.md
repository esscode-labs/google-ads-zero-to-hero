# Laboratorio 9: Revisa las acciones de conversión

Lección 9 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-09/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `conversion_lint.py` y lee los ocho códigos.
2. Rellena `conversion_lint(spec)`: acciones principales, forma de contar, valores, pruebas, datos personales en la URL y consentimiento.
3. Usa `urllib.parse.parse_qs` para la cadena de consulta.
4. Ejecuta `python -m checks lab-09`.

## Resultado esperado

La comprobación muestra `PASS lab-09`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-09
```

La respuesta de referencia está en `solutions/lab-09-conversions/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
