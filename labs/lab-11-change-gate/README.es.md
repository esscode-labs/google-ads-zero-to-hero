# Laboratorio 11: Controla un registro de cambios

Lección 11 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-11/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `change_gate.py` y lee los cinco códigos.
2. Rellena `change_gate(log)`: motivos, expectativas, saltos de presupuesto, cambios del mismo día y cambios con menos de 7 días de diferencia.
3. Ordena el registro por fecha antes de comparar vecinos.
4. Ejecuta `python -m checks lab-11`.

## Resultado esperado

La comprobación muestra `PASS lab-11`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-11
```

La respuesta de referencia está en `solutions/lab-11-change-gate/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
