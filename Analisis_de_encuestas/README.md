# Análisis de encuestas · Experiencia al caminar en La Aurora

Semillero SUT (EAFIT) · Encuesta de experiencia al caminar · Corte de 48 encuestas, 26 de noviembre de 2026

## Qué hay en esta carpeta

| Archivo | Para qué sirve |
|---|---|
| `Perfil_encuestados_La_Aurora.ipynb` | Carga la encuesta, la verifica, la limpia y produce los gráficos del perfil. **Ábranlo primero.** Va sin salidas en GitHub (ver *Manejo de los datos*). |
| `Guia_de_analisis.md` | Las preguntas que orientan el análisis, sección por sección (versión para leer en GitHub). |
| `Guia_de_analisis_Perfil_encuestados_La_Aurora.docx` | La misma guía en Word. |
| `Datos/` | Aquí va el Excel de la encuesta, **solo en tu computador**. Git ignora esta carpeta. Ver `Datos/README.md`. |

## Cómo correr el notebook

1. Pide al profesor `ENCUESTA_DE_EXPERIENCIA_AL_CAMINAR1-48_sin_datos_personales.xlsx` y guárdalo en `Analisis_de_encuestas/Datos/`.
2. Desde la carpeta del repositorio: `conda activate ox` y `jupyter lab`.
3. Abre `Analisis_de_encuestas/Perfil_encuestados_La_Aurora.ipynb` y ejecuta todo (*Run → Run All Cells*).

Si aparece `FileNotFoundError`, el Excel no está en `Datos/` o el nombre no coincide con `RUTA_EXCEL` (primera celda de código).

## Del notebook a la guía

El notebook prepara los datos; la guía dice qué preguntarles. Cada sección de la guía corresponde a una parte del notebook:

| Sección de la guía | Dónde mirar en el notebook | Variables en `d` |
|---|---|---|
| 1. Calidad del dato | §2 Verificar y §3 Limpiar | diccionarios `RECODIF_…` y `CORRECCION_FECHA` |
| 2. Quiénes son | §5.1 | `genero`, `edad`, `grupo_edad`, `estrato_cat`, `ocupacion`, `vehiculos`, `limitacion` |
| 3. Cómo es su recorrido | §5.2 | `motivo`, `frecuencia`, `minutos`, `rango_min`, `otromodo`, `compania`, `razon` |
| 4. Qué valoran | §5.3 | `importante`, `I1`…`I10`, `A1`…`A16` |
| 5. Trabajo de campo | §5.4 | `fecha`, `encuestador` |
| 6. Para ir más allá | todo lo anterior | `experiencia` (promedio E1–E6), `E7` |

Herramientas que ya trae el notebook:

- `d` es la tabla limpia, una fila por persona. Las escalas (E, A, I) ya son números; "NS/NA" y los vacíos quedan como faltantes.
- `barras("variable", "Título")` dibuja cualquier variable separada por género. `conteo("variable")` devuelve la tabla.
- `motivo`, `vehiculos`, `otromodo` y `compania` son de selección múltiple: cada celda es una lista. Para contarlas, usen `d.explode("motivo")`.
- Para cruzar dos variables: `pd.crosstab(d["razon"], d["estrato_cat"])`.

## Cómo trabajar

1. **Hagan una copia** del notebook con el nombre del grupo (`Perfil_..._grupo1.ipynb`) y escriban sus análisis en la sección final, *Sus análisis*.
2. **No editen el Excel a mano.** Si encuentran un error o no están de acuerdo con una recodificación, cámbienla en los diccionarios de la §3 y anoten por qué. Así todos parten de los mismos datos.
3. **Cada respuesta lleva su número de casos.** Con 48 encuestas, una persona equivale a unos 2 puntos porcentuales.
4. **Ejecuten todo de nuevo** (*Restart & Run All*) antes de entregar, para confirmar que el notebook corre de principio a fin.
5. **Antes de hacer commit, borren las salidas** (*Edit → Clear Outputs of All Cells*), para que no se suba ninguna tabla con respuestas individuales.

## Manejo de los datos

- El Excel no tiene datos de contacto, pero sí las respuestas de personas reales del barrio. Se usa solo para el semillero: **no se sube a repositorios públicos ni se comparte fuera del grupo**. Por eso `Datos/` está en `.gitignore`.
- El archivo original con los datos de la rifa lo guarda el profesor y no se distribuye.
- Los notebooks se suben **sin salidas**: el registro por persona (§6) y algunas tablas muestran respuestas individuales.

## Cuando llegue un nuevo corte

Reemplacen el Excel en `Datos/`, actualicen `RUTA_EXCEL` y lean primero la §2 (verificación): con datos nuevos aparecen errores nuevos, y la corrección de fechas y las recodificaciones pueden necesitar ajustes.

## Contacto

Juan Pablo Ospina Zapata, docente responsable del Semillero SUT.
