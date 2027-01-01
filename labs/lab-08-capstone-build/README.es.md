# Laboratorio 8: Punto de control 1 del proyecto final: deja el plan listo para lanzar

Lección 8 del curso «Anuncios de búsqueda de cero a experto». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: el evaluador de `checks/scorer.py` lee tu `plan.json`.

1. Abre `plan.json`: el plan de la tienda ficticia Juniper Bakehouse, con problemas en la parte de construcción.
2. Ejecuta `python -m checks lab-08` y corrige el primer elemento que nombra la pista; repite hasta que pase.
3. Usa lo que enseñaron los laboratorios 4 a 7. Cada número es un supuesto sintético; nunca pongas un ID de cuenta real en el plan.
4. Ejecuta `python -m checks lab-08`.

## Resultado esperado

La comprobación muestra `PASS lab-08`. Al aprobar también muestra las tres puntuaciones: build, measure y operate. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-08
```

La respuesta de referencia está en `solutions/lab-08-capstone-build/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
