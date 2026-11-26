"""
Ingesta de la altura del río Paraná (INA, Sistema de Alerta Hidrológico).

Uso (desde la carpeta raíz del proyecto, con el entorno activado):
    python src/ingesta/rio.py            descarga las estaciones que falten
    python src/ingesta/rio.py --forzar   vuelve a descargar todas

Lee las estaciones y fechas desde config.yaml (sección "rio"). No necesita clave.
Salidas (datos crudos):
    data/raw/rio/altura_<estacion>.csv      una por estación
    data/raw/rio/altura_todas.csv           todas juntas, con columnas estacion y zona
"""

import sys
import time
from datetime import date
from io import StringIO
from pathlib import Path

import pandas as pd
import requests
import yaml

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "data" / "raw" / "rio"


def cargar_config() -> dict:
    with open(RAIZ / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def pedir_anio(url_base: str, series_id: int, anio: int, hasta: date) -> pd.DataFrame:
    """Pide al INA las observaciones de una serie para un año calendario."""
    desde = date(anio, 1, 1)
    fin = min(date(anio, 12, 31), hasta)
    params = {
        "tipo": "puntual",
        "series_id": series_id,
        "timestart": desde.isoformat(),
        "timeend": fin.isoformat(),
        "format": "csvless",   # CSV simple, sin encabezado
        "no_id": "true",       # sin la columna de identificador
    }
    for intento in range(3):
        try:
            r = requests.get(f"{url_base}/getObservaciones", params=params, timeout=60)
        except requests.RequestException as e:
            print(f"    reintento {intento + 1}: {e}")
            time.sleep(5)
            continue
        if 400 <= r.status_code < 500:
            sys.exit(f"El INA rechazó el pedido (HTTP {r.status_code}): {r.text.strip()[:300]}")
        if r.ok:
            texto = r.text.strip()
            if not texto:
                return pd.DataFrame()
            # Formato csvless: col 1 = inicio, col 2 = fin, última col = valor
            df = pd.read_csv(StringIO(texto), header=None)
            return pd.DataFrame({
                "fecha": pd.to_datetime(df.iloc[:, 0], errors="coerce", utc=True),
                "altura_m": pd.to_numeric(df.iloc[:, -1], errors="coerce"),
            }).dropna()
        print(f"    reintento {intento + 1}: HTTP {r.status_code}")
        time.sleep(5)
    print(f"    [!] no se pudo descargar {anio}")
    return pd.DataFrame()


def main():
    forzar = "--forzar" in sys.argv
    cfg = cargar_config()["rio"]
    inicio = date.fromisoformat(cfg["inicio"])
    hoy = date.today()
    SALIDA.mkdir(parents=True, exist_ok=True)

    todas = []
    for est in cfg["estaciones"]:
        nombre = est["nombre"].lower().replace(" ", "_")
        archivo = SALIDA / f"altura_{nombre}.csv"
        if archivo.exists() and not forzar:
            print(f"{archivo.name} ya existe: se omite (usá --forzar para rehacerlo).")
            serie = pd.read_csv(archivo, parse_dates=["fecha"])
        else:
            print(f"\n=== {est['nombre']} (serie {est['series_id']}) ===")
            partes = []
            for anio in range(inicio.year, hoy.year + 1):
                df = pedir_anio(cfg["url_base"], est["series_id"], anio, hoy)
                print(f"  {anio}: {len(df)} registros")
                if not df.empty:
                    partes.append(df)
                time.sleep(0.5)  # no saturar el servidor del INA
            if not partes:
                print(f"[!] No llegaron datos para {est['nombre']}.")
                continue
            serie = pd.concat(partes, ignore_index=True).drop_duplicates("fecha").sort_values("fecha")
            serie.to_csv(archivo, index=False)
            print(f"  Guardado en {archivo.relative_to(RAIZ)} ({len(serie)} registros, "
                  f"altura entre {serie.altura_m.min():.2f} y {serie.altura_m.max():.2f} m)")
        serie["estacion"] = est["nombre"]
        serie["zona"] = est["zona"]
        todas.append(serie)

    if todas:
        combinado = pd.concat(todas, ignore_index=True)
        combinado.to_csv(SALIDA / "altura_todas.csv", index=False)
        print(f"\nResumen: {len(combinado):,} registros de {len(todas)} estaciones "
              f"en data/raw/rio/altura_todas.csv")
        print(combinado.groupby("estacion")["altura_m"].describe()[["count", "min", "mean", "max"]].round(2))


if __name__ == "__main__":
    main()
