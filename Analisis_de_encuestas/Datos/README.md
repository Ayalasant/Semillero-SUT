# Datos de la encuesta (no se suben a GitHub)

Esta carpeta guarda el Excel de la encuesta **solo en el computador de cada integrante**. Git la ignora (ver `.gitignore`), así que nada de lo que pongas aquí se sube al repositorio, que es público.

## Qué archivo va aquí

`ENCUESTA_DE_EXPERIENCIA_AL_CAMINAR1-48_sin_datos_personales.xlsx`

Es el consolidado de 48 encuestas (corte del 26 de noviembre de 2026), sin nombres ni teléfonos de la rifa. Pídelo al profesor y guárdalo aquí con ese nombre exacto: es el que lee `Perfil_encuestados_La_Aurora.ipynb` (variable `RUTA_EXCEL`).

## Por qué no está en GitHub

Aunque el archivo no tiene datos de contacto, sí tiene las respuestas de personas reales del barrio (edad, estrato, ocupación, limitaciones, recorridos). Según el manejo de datos acordado para el semillero, se usa solo dentro del grupo: **no se sube a repositorios públicos ni se comparte fuera del grupo**. El archivo original, con los datos de la rifa, lo guarda el profesor y no se distribuye.

Por la misma razón, el notebook se sube **sin salidas** (sin tablas ni gráficos ejecutados): la sección 6 muestra un registro por persona.

## Cuando llegue un nuevo corte

Reemplaza el Excel en esta carpeta, actualiza `RUTA_EXCEL` en el notebook si cambia el nombre y revisa primero la sección 2 (verificación).
