"""
pendientes.py
=============

Pendientes de la red peatonal y tiempos de caminata con la función de Tobler.

    1. recortar_dem                 -> recorta el DEM grande (ANADEM) a la zona de estudio
    2. cargar_dem / muestrear       -> lee el DEM recortado e interpola la elevación en cualquier punto
    3. asignar_elevacion_nodos      -> atributo `elevacion_m` en cada nodo
    4. agregar_pendientes_tobler    -> pendiente y tiempo de caminata (Tobler) en cada arista
    5. tiempos_a_destinos           -> minutos por la red hasta (o desde) un conjunto de nodos
    6. resumen_pendientes           -> tabla de la longitud de red por rango de pendiente

Convenciones:
    * El grafo es el MultiDiGraph PROYECTADO (EPSG:9377) que produce
      Red_peatonal/01_Proceso_y_uso_de_OSMNX.ipynb (`Red_Aurora.graphml` o `Red_Aurora_POIs.graphml`).
    * Cada arista va de `u` a `v` y su geometría empieza en `u`. Por eso la
      pendiente tiene signo: positiva = subiendo en el sentido u -> v. La arista
      del sentido contrario (v -> u) tiene la misma pendiente con el signo opuesto,
      y Tobler le asigna otro tiempo: subir y bajar no cuestan lo mismo.

Función de Tobler (Tobler, 1993):
    velocidad [km/h] = 6 · exp(−3,5 · |S + 0,05|),   S = dh/dx (pendiente, sin %)
    En plano (S = 0) da 5,04 km/h; la velocidad máxima, 6 km/h, ocurre bajando
    suavemente (S = −0,05).

Autor: Santiago Ayala Martínez — Semillero SUT 2026
"""

from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
import rasterio
from pyproj import Transformer
from rasterio.mask import mask
from scipy.ndimage import map_coordinates
from shapely.geometry import LineString

CRS_METRICO = "EPSG:9377"

# Rangos de pendiente para mapas y tablas (fracciones, no %)
RANGOS_PENDIENTE = [0, 0.05, 0.10, 0.15, 0.25, np.inf]
ETIQUETAS_PENDIENTE = ["0–5 %", "5–10 %", "10–15 %", "15–25 %", "> 25 %"]


# ---------------------------------------------------------------------------
# Función de Tobler
# ---------------------------------------------------------------------------
def tobler_kmh(pendiente):
    """Velocidad de caminata (km/h) según Tobler para una pendiente dh/dx."""
    return 6.0 * np.exp(-3.5 * np.abs(np.asarray(pendiente) + 0.05))


VELOCIDAD_PLANO_KMH = float(tobler_kmh(0.0))  # ≈ 5,04 km/h


# ---------------------------------------------------------------------------
# 1-2. DEM
# ---------------------------------------------------------------------------
def recortar_dem(ruta_dem, territorio, salida, buffer_m: float = 500):
    """Recorta el DEM al rectángulo que encierra el territorio + `buffer_m`.

    Conserva el CRS y la resolución originales (no remuestrea), así que los
    valores del recorte son exactamente los del DEM completo.
    """
    with rasterio.open(ruta_dem) as src:
        zona = territorio.to_crs(CRS_METRICO).buffer(buffer_m).to_crs(src.crs).union_all()
        datos, transform = mask(src, [zona.envelope], crop=True)
        perfil = src.profile.copy()
    perfil.update(height=datos.shape[1], width=datos.shape[2], transform=transform,
                  compress="deflate")
    with rasterio.open(salida, "w", **perfil) as dst:
        dst.write(datos)
    return salida


def cargar_dem(ruta):
    """Lee el DEM recortado. Devuelve un diccionario con la matriz y su georreferencia."""
    with rasterio.open(ruta) as src:
        z = src.read(1).astype(float)
        if src.nodata is not None:
            z[z == src.nodata] = np.nan
        return {"z": z, "transform": src.transform, "crs": src.crs,
                "resolucion": src.res, "limites": src.bounds}


def muestrear(dem, xs, ys, crs_xy=CRS_METRICO):
    """Elevación (m) en los puntos (xs, ys), por interpolación bilineal.

    Los puntos vienen en `crs_xy` (por defecto EPSG:9377) y se llevan al CRS del DEM.
    """
    a_dem = Transformer.from_crs(crs_xy, dem["crs"], always_xy=True)
    lon, lat = a_dem.transform(np.asarray(xs, float), np.asarray(ys, float))
    col, fila = ~dem["transform"] * (np.asarray(lon), np.asarray(lat))
    # map_coordinates mide desde el centro del primer píxel: restar medio píxel
    return map_coordinates(dem["z"], [np.asarray(fila) - 0.5, np.asarray(col) - 0.5],
                           order=1, mode="nearest")


# ---------------------------------------------------------------------------
# 3-4. Elevación de nodos, pendiente y tiempo de las aristas
# ---------------------------------------------------------------------------
def asignar_elevacion_nodos(G: nx.MultiDiGraph, dem) -> nx.MultiDiGraph:
    """Agrega `elevacion_m` a cada nodo."""
    nodos = list(G.nodes)
    z = muestrear(dem, [G.nodes[n]["x"] for n in nodos], [G.nodes[n]["y"] for n in nodos],
                  G.graph["crs"])
    nx.set_node_attributes(G, dict(zip(nodos, np.round(z, 2))), name="elevacion_m")
    return G


def _geometria(G, u, v, d):
    if "geometry" in d:
        return d["geometry"]
    return LineString([(G.nodes[u]["x"], G.nodes[u]["y"]), (G.nodes[v]["x"], G.nodes[v]["y"])])


def agregar_pendientes_tobler(G: nx.MultiDiGraph, dem, paso_m: float = 10.0) -> nx.MultiDiGraph:
    """Calcula la pendiente y el tiempo de caminata de cada arista.

    La arista se recorre por su geometría en tramos de `paso_m` metros. En cada
    tramo se interpola la elevación del DEM en sus extremos, se calcula su
    pendiente y su velocidad con Tobler, y el tiempo de la arista es la suma de
    los tiempos de sus tramos. Así, una calle que sube y luego baja no se
    confunde con una plana.

    Atributos que agrega a cada arista:
        elev_inicio_m, elev_fin_m   elevación en u y en v
        desnivel_m                  elev_fin − elev_inicio (signo: + sube de u a v)
        subida_m, bajada_m          metros acumulados de subida y de bajada
        pendiente                   desnivel_m / length (con signo)
        pendiente_abs               promedio de |pendiente| de los tramos, ponderado por longitud
        pendiente_max               |pendiente| del tramo más empinado
        rango_pendiente             etiqueta de ETIQUETAS_PENDIENTE según pendiente_abs
        tiempo_plano_s              length / velocidad de Tobler en plano (5,04 km/h)
        tiempo_tobler_s             suma de los tiempos de los tramos
        vel_tobler_kmh              velocidad media de la arista
    """
    for u, v, k, d in G.edges(keys=True, data=True):
        geom = _geometria(G, u, v, d)
        largo_geom = geom.length
        largo = d.get("length", largo_geom)
        n = max(1, int(np.ceil(largo_geom / paso_m)))
        dist = np.linspace(0, largo_geom, n + 1)
        pts = [geom.interpolate(t) for t in dist]
        z = muestrear(dem, [p.x for p in pts], [p.y for p in pts], G.graph["crs"])

        dl = np.diff(dist) * (largo / largo_geom)   # tramos en la longitud oficial de la arista
        dz = np.diff(z)
        s = np.divide(dz, dl, out=np.zeros_like(dz), where=dl > 0)
        t = float(np.sum(dl / (tobler_kmh(s) / 3.6)))

        d["elev_inicio_m"] = round(float(z[0]), 2)
        d["elev_fin_m"] = round(float(z[-1]), 2)
        d["desnivel_m"] = round(float(z[-1] - z[0]), 2)
        d["subida_m"] = round(float(dz[dz > 0].sum()), 2)
        d["bajada_m"] = round(float(-dz[dz < 0].sum()), 2)
        d["pendiente"] = round(float((z[-1] - z[0]) / largo), 4) if largo > 0 else 0.0
        d["pendiente_abs"] = round(float(np.sum(np.abs(s) * dl) / dl.sum()), 4) if dl.sum() > 0 else 0.0
        d["pendiente_max"] = round(float(np.abs(s).max()), 4)
        d["rango_pendiente"] = str(pd.cut([d["pendiente_abs"]], RANGOS_PENDIENTE,
                                          labels=ETIQUETAS_PENDIENTE, include_lowest=True)[0])
        d["tiempo_plano_s"] = round(largo / (VELOCIDAD_PLANO_KMH / 3.6), 2)
        d["tiempo_tobler_s"] = round(t, 2)
        d["vel_tobler_kmh"] = round(largo / t * 3.6, 3) if t > 0 else VELOCIDAD_PLANO_KMH
    return G


# ---------------------------------------------------------------------------
# 5. Tiempos por la red
# ---------------------------------------------------------------------------
def tiempos_a_destinos(G: nx.MultiDiGraph, destinos, peso="tiempo_tobler_s",
                       sentido="hacia") -> pd.Series:
    """Minutos por la red desde cada nodo hasta el destino más cercano (o al revés).

    sentido="hacia": tiempo de ir DE cada nodo AL destino (p. ej. de la casa a la estación).
    sentido="desde": tiempo de ir DEL destino A cada nodo (de la estación a la casa).
    Con Tobler los dos sentidos difieren, porque subir es más lento que bajar.
    """
    H = G.reverse(copy=False) if sentido == "hacia" else G
    seg = nx.multi_source_dijkstra_path_length(H, set(destinos), weight=peso)
    return pd.Series(seg, name=f"min_{sentido}").div(60)


# ---------------------------------------------------------------------------
# 6. Resumen
# ---------------------------------------------------------------------------
def resumen_pendientes(G: nx.MultiDiGraph) -> pd.DataFrame:
    """Longitud de red por rango de pendiente (cada calle contada una vez)."""
    filas = [(d["rango_pendiente"], d["length"]) for u, v, k, d in G.edges(keys=True, data=True)]
    df = pd.DataFrame(filas, columns=["rango", "longitud_m"])
    tabla = df.groupby("rango", observed=True)["longitud_m"].sum().reindex(ETIQUETAS_PENDIENTE).fillna(0) / 2
    out = tabla.to_frame("longitud_km").div(1000)
    out["porcentaje"] = 100 * out["longitud_km"] / out["longitud_km"].sum()
    return out.round(2)
