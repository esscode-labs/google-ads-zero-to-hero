# Laboratorio 10: Elige una estrategia de puja

Lección 10 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-10/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `bidding.py` y lee las reglas del curso (los umbrales son números de enseñanza).
2. Rellena `pick_bidding(stats)`: el nombre de una estrategia y un indicador de espera.
3. Prueba una tienda con 14 conversiones y otra con 45 y anota qué cambia.
4. Ejecuta `python -m checks lab-10`.

## Resultado esperado

La comprobación muestra `PASS lab-10`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-10
```

La respuesta de referencia está en `solutions/lab-10-bidding/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
