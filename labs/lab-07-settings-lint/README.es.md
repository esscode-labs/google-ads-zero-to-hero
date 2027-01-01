# Laboratorio 7: Revisa los ajustes de una campaña

Lección 7 del curso «Anuncios de búsqueda de cero a experto». Unos 7 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada de aquí habla con una cuenta de anuncios, un servidor o una red; todo es sintético y la tienda ficticia es Juniper Bakehouse.

## Tarea

Material: `data/fixtures/ads/lab-07/` (las respuestas esperadas las usa solo la comprobación).

1. Abre `settings_lint.py` y lee los ocho códigos.
2. Rellena `settings_lint(campaign)`: redes, opción de ubicación, idioma, zona horaria y el calendario.
3. En el calendario, las horas 7-12 y 12-18 se tocan pero no se solapan.
4. Ejecuta `python -m checks lab-07`.

## Resultado esperado

La comprobación muestra `PASS lab-07`. Una comprobación que falla nombra el primer problema y da una pista.

## Compruébalo

```
python -m checks lab-07
```

La respuesta de referencia está en `solutions/lab-07-settings-lint/`: ábrela después de pasar la comprobación. Cada regla de aquí es una regla del curso que puedes probar; el comportamiento actual de Google Ads cambia, así que consulta la ayuda oficial antes de apoyarte en cualquiera de ellas.
