# Laboratorio 1: Ejecuta una subasta diminuta

Lección 1 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-01/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `auction.py` y lee las cinco reglas (ranking del anuncio = precio máximo por clic x calidad).
2. Rellena `run_auction(case)`: quédate con los participantes elegibles, ordénalos, muestra los primeros y calcula el precio de cada uno con el participante de abajo.
3. Fíjate en el escenario a: quien tiene el precio máximo más bajo puede ganar la posición 1.
4. Ejecuta `python -m checks lab-01`.

## Resultado esperado

La comprobación muestra `PASS lab-01`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-01
```

La respuesta de referencia está en `solutions/lab-01-auction/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
