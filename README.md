# Semillero SUT

## Modelación computacional de caminabilidad en La Aurora (Medellín)

**Autor:** Santiago Ayala Martínez · Semillero SUT 2026 · Universidad EAFIT

---

## 📖 Descripción

Este repositorio reúne el trabajo computacional del análisis de **caminabilidad y accesibilidad peatonal** en el sector de **La Aurora** (Medellín), un barrio de ladera conectado con la ciudad por la Línea J del Metrocable. El análisis tiene **dos enfoques complementarios**:

| Enfoque | Pregunta | Carpeta | Estado |
|---|---|---|---|
| 🗺️ **Red peatonal** | ¿Cómo es la red por la que se camina: su forma, sus pendientes y cuánto se tarda en recorrerla? | [`Red_peatonal/`](Red_peatonal/) | ✅ Red limpia con POIs · ✅ Pendientes y tiempos con Tobler |
| 🗣️ **Encuestas** | ¿Quiénes caminan el barrio, por qué y cómo viven la experiencia? | [`Analisis_de_encuestas/`](Analisis_de_encuestas/) | ✅ Perfil de encuestados (48 encuestas) · 🚧 Análisis por grupos |

Los dos enfoques se encuentran en una pregunta central del semillero: **¿coincide lo que miden los modelos de la red con lo que vive la gente al caminar?** Por ejemplo, la pendiente calculada sobre la red frente a cómo califican los encuestados la exigencia de las pendientes (A3) y su importancia (I2).

---

## 🗺️ Enfoque 1 · Red peatonal

### 1.1 Construcción de la red · [`01_Proceso_y_uso_de_OSMNX.ipynb`](Red_peatonal/01_Proceso_y_uso_de_OSMNX.ipynb)

Parte de la red peatonal de OpenStreetMap y termina con un grafo limpio, con los **puntos de interés integrados como nodos**.

![Flujo de preparación de la red](Images/Aurora_flujo_red.png)

| Paso | Qué se hace | Función (`src/red_peatonal.py`) |
|---|---|---|
| 1 | Descarga de la red `walk` de OSM dentro del territorio + 300 m (o carga de la red AMVA ya guardada) | `descargar_red`, `cargar_red_desde_gpkg` |
| 2 | Recorte por el polígono del territorio de análisis (límite + buffer de 20 m) | `recortar_red` |
| 3 | Exclusión de los ejes retirados por el equipo (lista en CSV, editable) | `aplicar_exclusiones` |
| 4 | Eliminación de nodos y ejes que no conectan con la red (se conserva el componente principal) | `conservar_componente_principal` |
| 5 | Proyección a EPSG:9377, recálculo de `street_count` y verificación | `recalcular_street_count`, `verificar_red` |
| 6 | Integración de los puntos de interés: cada POI se proyecta sobre la arista más cercana, que se divide para crear un nodo de acceso | `integrar_pois` |
| 7 | Exportación a GeoPackage (QGIS) y GraphML (Python) | `exportar_red` |

![Puntos de interés integrados a la red](Images/Aurora_pois_integrados.png)

### 1.2 Pendientes y tiempos de caminata con Tobler · [`02_Pendientes_y_Tobler.ipynb`](Red_peatonal/02_Pendientes_y_Tobler.ipynb)

Agrega a la red la **elevación** (modelo de terreno ANADEM, 30 m), la **pendiente** de cada tramo y el **tiempo de caminata** con la función de Tobler, que es distinto subiendo y bajando:

$$v = 6 \, e^{-3.5 \, |S + 0.05|} \ \text{km/h}, \qquad S = \frac{dh}{dx}$$

| Paso | Qué se hace | Función (`src/pendientes.py`) |
|---|---|---|
| 1 | Recorte del DEM ANADEM a La Aurora + 500 m | `recortar_dem`, `cargar_dem` |
| 2 | Elevación de cada nodo (interpolación bilineal) | `asignar_elevacion_nodos` |
| 3 | Pendiente de cada arista, recorriéndola en tramos de 10 m (con signo: sube o baja en el sentido u → v) | `agregar_pendientes_tobler` |
| 4 | Tiempo de cada arista con Tobler y, como referencia, en plano (5,04 km/h) | `agregar_pendientes_tobler` |
| 5 | Minutos por la red hasta y desde la estación del Metrocable | `tiempos_a_destinos` |

**Primeros resultados:**
- Los nodos de la red van de 1.763 a 1.944 m s. n. m.: **181 m de desnivel**. La pendiente media de la red es **9,3 %**, y el **39 %** de su longitud supera el 10 %.
- Con Tobler, recorrer la red toma **25 % más** que en plano.
- La mediana del tiempo a pie hasta la estación pasa de **7,1 min en plano a 9,0 min con pendiente**. Los nodos a 15 minutos o menos bajan del 88 % al 77 %.

![Pendientes de la red](Images/Aurora_pendientes.png)

![Tiempo a pie hasta el Metrocable](Images/Aurora_tiempos_metrocable.png)

> Con celdas de 30 m, el DEM suaviza escaleras y tramos cortos muy empinados: las pendientes son un mínimo. Las limitaciones están en la sección 7 del notebook.

### Salidas de la red (`GPKG/Aurora/Resultados/`)

| Archivo | Capas | Uso |
|---|---|---|
| `Red_Aurora.gpkg` / `.graphml` | `nodos`, `ejes` | Índices de morfología y centralidad (red **sin** POIs, para no alterar grados ni intersecciones) |
| `Red_Aurora_POIs.gpkg` / `.graphml` | `nodos`, `ejes`, `pois`, `lineas_ajuste` | Accesibilidad a servicios y revisión del ajuste de cada POI en QGIS |
| `Red_Aurora_Tobler.gpkg` / `.graphml` | `nodos`, `ejes` | Igual que `Red_Aurora`, con elevación, pendiente y tiempos (`tiempo_tobler_s`) |
| `Red_Aurora_POIs_Tobler.gpkg` / `.graphml` | `nodos`, `ejes`, `pois` | Igual que `Red_Aurora_POIs`, con elevación, pendiente y tiempos |
| `Tiempos_Metrocable_Aurora.csv` | — | Minutos de cada nodo hasta y desde la estación, en plano y con Tobler |
| `Ejes_excluidos.gpkg` | `excluidos` | Ejes retirados de la red, para ubicarlos en QGIS |

Todas las capas de resultados están en **EPSG:9377** (MAGNA-SIRGAS Origen Nacional). En las redes con POIs, los nodos creados tienen id negativo y el atributo `tipo_nodo = "poi"`. Para volver a cargar una red en Python: `ox.io.load_graphml(ruta)`; para usar los tiempos con pendiente: `weight="tiempo_tobler_s"`.

---

## 🗣️ Enfoque 2 · Análisis de encuestas

### Perfil de las personas encuestadas · [`Perfil_encuestados_La_Aurora.ipynb`](Analisis_de_encuestas/Perfil_encuestados_La_Aurora.ipynb)

La **Encuesta de experiencia al caminar** se aplicó por intercepción a peatones de La Aurora (corte de **48 encuestas**, 26 de noviembre de 2026). El notebook:

1. Carga el Excel consolidado y elimina cualquier columna con datos de contacto.
2. Verifica la digitalización: identificadores, filtros de elegibilidad, fechas, valores fuera de escala y respuestas escritas a mano.
3. Limpia y recodifica, con cada decisión escrita en un diccionario visible y discutible.
4. Calcula los indicadores principales y grafica el perfil por género: quiénes son, cómo es su recorrido, qué valoran y cómo fue el trabajo de campo.

La encuesta tiene cuatro bloques que se cruzan con la red:

| Bloque | Variables | Qué mide |
|---|---|---|
| Recorrido | 1.01–1.08 | Origen, destino, motivo, duración, frecuencia, compañía y otros modos |
| Experiencia | E1–E7 | Valoración del recorrido (1 = muy mala, 5 = muy buena) |
| Evaluación del entorno | A1–A16 | Andenes, pendientes, cruces, seguridad, sombra, comercio, limpieza… |
| Importancia | I1–I10 y 6.11 | Qué atributos pesan más al caminar |

Las preguntas de análisis, sección por sección, están en la [guía de análisis](Analisis_de_encuestas/Guia_de_analisis.md).

> 🔒 **Los datos de la encuesta no están en GitHub.** Son respuestas de personas reales del barrio y el repositorio es público. El Excel se pide al profesor y se guarda en `Analisis_de_encuestas/Datos/`, que Git ignora. Los notebooks de encuestas se suben **sin salidas**. Detalles en [`Analisis_de_encuestas/README.md`](Analisis_de_encuestas/README.md).

---

## 📂 Estructura del repositorio

```
Semillero-SUT/
├── Red_peatonal/                              # 🗺️ Enfoque 1
│   ├── 01_Proceso_y_uso_de_OSMNX.ipynb        #   construcción de la red e integración de POIs
│   └── 02_Pendientes_y_Tobler.ipynb           #   elevación, pendientes y tiempos con Tobler
├── Analisis_de_encuestas/                     # 🗣️ Enfoque 2
│   ├── Perfil_encuestados_La_Aurora.ipynb     #   carga, verificación, limpieza y perfil
│   ├── Guia_de_analisis.md / .docx            #   preguntas para el análisis
│   ├── README.md                              #   cómo trabajar y manejo de los datos
│   └── Datos/                                 #   Excel de la encuesta (NO se sube)
│       └── README.md
├── src/                                       # Funciones reutilizables
│   ├── red_peatonal.py                        #   flujo de la red
│   └── pendientes.py                          #   DEM, pendientes y Tobler
├── GPKG/
│   ├── Descargas/                             # Redes descargadas de OSM con OSMnx
│   │   ├── Medellin.gpkg                      #   polígono del municipio
│   │   ├── Walk_nodes_AMVA.gpkg               #   nodos de la red peatonal del AMVA
│   │   └── Walk_edges_AMVA.gpkg               #   ejes de la red peatonal del AMVA (~63 MB)
│   └── Aurora/
│       ├── Entradas/                          # Insumos del análisis
│       │   ├── Territorio_de_analisis_Aurora.gpkg
│       │   ├── Puntos_de_interes_Aurora.gpkg
│       │   ├── Construcciones_Aurora.gpkg            (catastro, EPSG:9377)
│       │   ├── Exclusiones_manuales_Aurora.csv       (ejes retirados por el equipo)
│       │   └── DEM_ANADEM_Aurora.tif                 (recorte del DEM, 30 m, EPSG:4674)
│       └── Resultados/                        # Salidas de los notebooks de la red
├── Images/                                    # Figuras de los notebooks y del README
├── environment.yml
├── .gitignore
└── README.md
```

---

## ⚙️ Requisitos e instalación

El proyecto usa Python a través de un entorno de **conda** llamado `ox`. Los comandos se ejecutan en el **Anaconda Prompt**.

**1. Clonar el repositorio** (una sola vez):

```bash
git clone https://github.com/Ayalasant/Semillero-SUT.git
cd Semillero-SUT
```

**2. Crear el entorno** (una sola vez), con las librerías de `environment.yml`:

```bash
conda env create -f environment.yml
```

Si ya tienes el entorno `ox`, actualízalo para que tenga las librerías nuevas (`rasterio`, `scipy` y `openpyxl`):

```bash
conda env update -f environment.yml
```

Librerías principales: [`osmnx`](https://osmnx.readthedocs.io/) 2.1, [`networkx`](https://networkx.org/), [`geopandas`](https://geopandas.org/), [`rasterio`](https://rasterio.readthedocs.io/), `scipy`, `pandas`, `openpyxl`, `matplotlib` y `jupyterlab`.

## 🚀 Uso

Cada vez que vayas a trabajar, desde la carpeta del repositorio:

```bash
cd Semillero-SUT
git pull
conda activate ox
jupyter lab
```

- **Red peatonal:** ejecuta `Red_peatonal/01_…` y después `Red_peatonal/02_…` (el segundo usa las redes que exporta el primero). Las opciones al inicio de cada notebook (`DESCARGAR`, `EJECUTAR_EJEMPLOS`, `RECORTAR_DEM`) están en `False` para trabajar con los datos ya guardados en el repositorio.
- **Encuestas:** guarda primero el Excel en `Analisis_de_encuestas/Datos/` y ejecuta `Perfil_encuestados_La_Aurora.ipynb`. Antes de hacer commit, borra las salidas (*Edit → Clear Outputs of All Cells*).

Para cambiar qué ejes se retiran de la red, edita `GPKG/Aurora/Entradas/Exclusiones_manuales_Aurora.csv` (columnas `u`, `v`, `key` de OSM) y vuelve a ejecutar los dos notebooks de la red.

---

## 🗺️ Zona de estudio

**La Aurora, Medellín, Antioquia, Colombia**: territorio de 1,56 km² (límite político-administrativo con buffer de 20 m, incluida la zona de la estación del Metrocable). La red final tiene 304 nodos y 27,8 km de calles peatonales, con 23 puntos de interés integrados y 181 m de desnivel entre sus nodos.

## 📚 Referencias

**Red peatonal**
- Boeing, G. (2017). OSMnx: New methods for acquiring, constructing, analyzing, and visualizing complex street networks. *Computers, Environment and Urban Systems*, 65, 126–139.
- Porta, S., Crucitti, P. y Latora, V. (2006). The network analysis of urban streets: a primal approach. *Environment and Planning B*, 33(5), 705–725.
- Riascos-Goyes, J. F., Lowry, M., Guarín-Zapata, N. y Ospina, J. P. (2025). Street network sub-patterns and travel mode. arXiv:2507.19648.
- Miranda-Parra, S. M. y Ospina, J. P. (2026). Assessment of simultaneous accessibility walking index (SAWI) to essential opportunities. *Cities*, 173, 106885.

**Pendientes y Tobler**
- Tobler, W. (1993). *Three presentations on geographical analysis and modeling* (Technical Report 93-1). National Center for Geographic Information and Analysis, Santa Bárbara.
- Laipelt, L., Comini de Andrade, B., Collischonn, W., de Amorim Teixeira, A., Paiva, R. C. D. y Ruhoff, A. (2024). ANADEM: A Digital Terrain Model for South America. *Remote Sensing*, 16(13), 2321. https://doi.org/10.3390/rs16132321

**Encuestas y caminabilidad**
- Valdivia Pallares, R. et al. (2026). Is the accessible truly walkable? Does proximity to services translate into walking? *Cities*, 179, 107448.

---

*Proyecto desarrollado en el marco del Semillero SUT 2026.*
