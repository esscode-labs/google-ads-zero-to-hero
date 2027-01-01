# Laboratorio 13: La lectura semanal

Lección 13 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-13/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `weekly_read.py` y lee las reglas, incluida la banda de ruido.
2. Rellena `weekly_read(this, last, rules)` y devuelve los códigos ordenados.
3. Una respuesta tranquila (lista vacía) es buena cuando el cambio está dentro del ruido.
4. Ejecuta `python -m checks lab-13`.

## Resultado esperado

La comprobación muestra `PASS lab-13`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-13
```

La respuesta de referencia está en `solutions/lab-13-weekly-read/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
