# Laboratorio 3: Calcula las cinco cifras a partir de totales

Lección 3 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-03/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `metrics.py` y lee las cinco fórmulas.
2. Rellena `metrics(rows)`: suma primero clics, impresiones, costo y conversiones, y divide una sola vez.
3. Devuelve `None` cuando un denominador sea cero y convierte los micros a unidades de moneda (divide entre 1.000.000).
4. Ejecuta `python -m checks lab-03`.

## Resultado esperado

La comprobación muestra `PASS lab-03`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-03
```

La respuesta de referencia está en `solutions/lab-03-metrics/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
