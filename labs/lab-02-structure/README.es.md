# Laboratorio 2: Revisa la estructura de un plan de campaña

Lección 2 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-02/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `structure_lint.py` y lee los siete códigos.
2. Rellena `structure_lint(plan)`: recorre los grupos de anuncios, reúne los códigos en un conjunto y devuélvelos ordenados.
3. Recuerda que el mismo texto de palabra clave con otro tipo de concordancia no es un duplicado.
4. Ejecuta `python -m checks lab-02`.

## Resultado esperado

La comprobación muestra `PASS lab-02`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-02
```

La respuesta de referencia está en `solutions/lab-02-structure/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
