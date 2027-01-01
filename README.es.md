# Anuncios de búsqueda de cero a experto: playground

Para usar con el curso. Datos sintéticos, tienda ficticia (Juniper Bakehouse, una panadería en línea; el dominio es `juniper-bakehouse.example.test`). Sin cuenta de anuncios real, sin ID de cuenta real, sin red.

Repositorio de práctica de un curso para principiantes sobre cómo construir y leer una campaña de búsqueda. Cada laboratorio se ejecuta **sin conexión** solo con la biblioteca estándar de Python: sin servidor, sin clave y sin iniciar sesión en ninguna plataforma de anuncios. Cada laboratorio es una pequeña función o un archivo de plan que arreglas: un modelo de subasta, un revisor de estructura, un calculador de métricas, la matemática del presupuesto, la concordancia de palabras clave y negativas, un revisor de anuncios, un revisor de ajustes, un revisor de conversiones, un selector de puja, una control de cambios, un lector de términos de búsqueda y una lectura semanal. Dos laboratorios (8 y 14) forman el **proyecto final**: arreglas un plan de campaña (`plan.json`) y un evaluador lo puntúa de 0 a 100 en tres partes: construir, medir y operar.

Las reglas que usan las comprobaciones (por ejemplo: un presupuesto diario debe comprar al menos 10 clics, un cambio necesita un motivo y 7 días de espera) son **reglas del curso** para que puedas probar tu razonamiento. Google Ads cambia a menudo sus menús, nombres y valores por defecto: consulta la ayuda oficial antes de apoyarte en cualquiera de ellas. Nada de esto es asesoría legal, fiscal ni financiera.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Haz clic en "Use this template" y luego en "Open in a codespace".
2. Espera a que se construya el contenedor (instala pytest por sí mismo).
3. En la terminal ejecuta `python -m checks all`. Deberías ver 14 líneas que empiezan por FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**En local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por lección con un README (inglés y español) y el archivo de partida. Los comandos se ejecutan desde esta carpeta raíz.
- `data/fixtures/ads/lab-NN/`: los escenarios que usan las comprobaciones; las respuestas esperadas están al lado. Los laboratorios 8 y 14 no tienen escenarios: `checks/scorer.py` puntúa tu `plan.json`.
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo.
- `checks/`: `python -m checks lab-03` muestra PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `--solutions` comprueba las soluciones de referencia (todas pasan; el plan del proyecto final puntúa 100, 100, 100).
- `tests/`: `pytest -q` prueba el propio repositorio: los archivos de partida fallan con una pista, las soluciones pasan, el evaluador detecta cada fallo por separado y los archivos compartidos son idénticos byte a byte a los del playground hermano `django-first-app-safely`.

## Laboratorios

| Lab | Lección | Carpeta | Qué escribes o arreglas |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-auction/` | `auction.py` |
| 02 | 2 | `labs/lab-02-structure/` | `structure_lint.py` |
| 03 | 3 | `labs/lab-03-metrics/` | `metrics.py` |
| 04 | 4 | `labs/lab-04-budget-math/` | `budget_math.py` |
| 05 | 5 | `labs/lab-05-keywords-negatives/` | `keyword_match.py` |
| 06 | 6 | `labs/lab-06-rsa-lint/` | `rsa_lint.py` |
| 07 | 7 | `labs/lab-07-settings-lint/` | `settings_lint.py` |
| 08 | 8 | `labs/lab-08-capstone-build/` | `plan.json` (punto de control 1 del proyecto final: construir) |
| 09 | 9 | `labs/lab-09-conversions/` | `conversion_lint.py` |
| 10 | 10 | `labs/lab-10-bidding/` | `bidding.py` |
| 11 | 11 | `labs/lab-11-change-gate/` | `change_gate.py` |
| 12 | 12 | `labs/lab-12-search-terms/` | `search_terms.py` |
| 13 | 13 | `labs/lab-13-weekly-read/` | `weekly_read.py` |
| 14 | 14 | `labs/lab-14-capstone-final/` | `plan.json` (punto de control 2 del proyecto final: medir y operar) |

Las lecciones 1 a 14 del curso corresponden a los laboratorios 1 a 14.

## Para los autores del curso

Los archivos compartidos se copian, nunca se importan entre carpetas: `checks/__init__.py`, `__main__.py`, `run.py`, `lib.py`, `pytest.ini`, `requirements.txt` y el archivo de exclusión son idénticos byte a byte a los del playground `django-first-app-safely` (`tests/test_shared_and_data.py` los vigila). `checks/vlib.py`, `checks/labs.py`, `checks/capstone.py`, `checks/scorer.py` y `checks/lab_NN.py` son propios de este curso.

## Qué comprueban de verdad los laboratorios

Los laboratorios ejecutan Python real (biblioteca estándar) sobre archivos sintéticos: cada comprobación llama a tu función con escenarios fijos y compara el resultado con una referencia, y el evaluador del proyecto final calcula valores reales a partir del plan (totales, topes, pasos, niveles de aprobación). No llaman a la API de Google Ads, no abren la interfaz real ni leen una cuenta real: las reglas son modelos simplificados del curso. Donde una lección nombra un menú o un ajuste de la plataforma real, está marcado UNVERIFIED en la lección y anotado en el archivo de revisión del responsable del curso.

## Solución de problemas

- `No module named checks`: ejecuta los comandos desde la carpeta raíz del playground (la que tiene este README).
- Una comprobación dice que falta un archivo: estás en la carpeta equivocada o borraste un archivo de partida. Restáuralo desde el repositorio.
