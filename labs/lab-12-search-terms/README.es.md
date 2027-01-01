# Laboratorio 12: Lee un informe de términos de búsqueda

Lección 12 del curso «Anuncios de búsqueda de cero a experto». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-12/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `search_terms.py` y lee las seis reglas en orden.
2. Rellena `find_waste(rows, rules)`: una propuesta por término y el gasto que ahorrarías.
3. Son propuestas: una persona aprueba cada negativa. Un señuelo es un término que parece malo pero convirtió.
4. Ejecuta `python -m checks lab-12`.

## Resultado esperado

La comprobación muestra `PASS lab-12`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-12
```

La respuesta de referencia está en `solutions/lab-12-search-terms/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
