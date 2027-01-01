# Laboratorio 14: Punto de control 2 del proyecto final: medir y operar

Lección 14 del curso «Anuncios de búsqueda de cero a experto». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: el evaluador de `checks/scorer.py` lee tu `plan.json`.

1. Abre `plan.json`: la parte de construcción ya está bien; medir y operar no.
2. Ejecuta `python -m checks lab-14` y corrige el primer elemento que nombra la pista; repite hasta que el evaluador muestre 100 en construir, medir y operar.
3. Cada cambio del registro necesita un nivel de aprobación (2 o 3, según la regla de la lección 11), quien aprueba y, en el nivel 3, un rollback escrito.
4. El evaluador es un conjunto de reglas del curso sobre datos sintéticos; nunca lee una cuenta real.
5. Ejecuta `python -m checks lab-14`.

## Resultado esperado

La comprobación muestra `PASS lab-14`. Al aprobar también muestra las tres puntuaciones: build, measure y operate. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-14
```

La respuesta de referencia está en `solutions/lab-14-capstone-final/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
