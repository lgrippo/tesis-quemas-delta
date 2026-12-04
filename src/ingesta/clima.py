"""
Ingesta de datos climáticos diarios (ERA5-Land y ERA5 a través de Open-Meteo).

Uso (desde la carpeta raíz del proyecto, con el entorno activado):
    python src/ingesta/clima.py            descarga los puntos que falten
    python src/ingesta/clima.py --forzar   vuelve a descargar todos

Lee los puntos, las variables y las fechas desde config.yaml (sección "clima").
No necesita clave.
Salidas (datos crudos):
    data/raw/clima/clima_<zona>.csv     uno por punto (zona del Delta)
    data/raw/clima/clima_todas.csv      todos juntos, con columnas zona, lat y lon
"""

import sys
import time
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests
import yaml

RAIZ = Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "data" / "raw" / "clima"
DEMORA_DIAS = 6   # ERA5-Land se publica con ~5 días de demora; dejamos 1 de margen
FUENTE = {}       # de qué modelo salió cada variable (se muestra al final)


def cargar_config() -> dict:
    with open(RAIZ / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def pedir_anio(cfg: dict, punto: dict, anio: int, hasta: date) -> pd.DataFrame:
    """Pide a Open-Meteo las variables diarias de un punto para un año calendario."""
    desde = date(anio, 1, 1)
    fin = min(date(anio, 12, 31), hasta)
    params = {
        "latitude": punto["lat"],
        "longitude": punto["lon"],
        "start_date": desde.isoformat(),
        "end_date": fin.isoformat(),
        "daily": ",".join(cfg["variables_diarias"]),
        "models": ",".join(cfg["modelos"]),   # varios modelos a la vez
        "timezone": cfg["zona_horaria"],   # obligatorio cuando se piden datos diarios
    }
    for intento in range(5):
        try:
            r = requests.get(cfg["url"], params=params, timeout=60)
        except requests.RequestException as e:
            print(f"    reintento {intento + 1}: {e}")
            time.sleep(5)
            continue
        if r.status_code == 429:
            # Límite de pedidos por minuto de la API gratuita: esperar y reintentar
            print("    límite de pedidos por minuto alcanzado: espero 65 segundos...")
            time.sleep(65)
            continue
        if 400 <= r.status_code < 500:
            # Open-Meteo explica el error en el campo "reason" (por ejemplo, una variable mal escrita)
            sys.exit(f"Open-Meteo rechazó el pedido (HTTP {r.status_code}): {r.text.strip()[:300]}")
        if r.ok:
            # Con varios modelos, cada variable llega una vez por modelo:
            # {"time": [...], "precipitation_sum_era5_land": [...], "precipitation_sum_era5": [...], ...}
            diario = pd.DataFrame(r.json()["daily"])
            df = pd.DataFrame({"fecha": pd.to_datetime(diario["time"])})
            for var in cfg["variables_diarias"]:
                df[var] = pd.NA
                for modelo in cfg["modelos"]:              # el primero que tenga datos gana
                    col = f"{var}_{modelo}"
                    if col in diario and diario[col].notna().any():
                        df[var] = diario[col]
                        FUENTE.setdefault(var, modelo)
                        break
            return df
        print(f"    reintento {intento + 1}: HTTP {r.status_code}")
        time.sleep(5)
    print(f"    [!] no se pudo descargar {anio}")
    return pd.DataFrame()


def main():
    forzar = "--forzar" in sys.argv
    cfg = cargar_config()["clima"]
    inicio = date.fromisoformat(cfg["inicio"])
    hasta = date.today() - timedelta(days=DEMORA_DIAS)
    SALIDA.mkdir(parents=True, exist_ok=True)

    todas = []
    for punto in cfg["puntos"]:
        archivo = SALIDA / f"clima_{punto['zona']}.csv"
        if archivo.exists() and not forzar:
            print(f"{archivo.name} ya existe: se omite (usá --forzar para rehacerlo).")
            serie = pd.read_csv(archivo, parse_dates=["fecha"])
        else:
            print(f"\n=== Delta {punto['zona']} ({punto['lat']}, {punto['lon']}) ===")
            partes = []
            for anio in range(inicio.year, hasta.year + 1):
                df = pedir_anio(cfg, punto, anio, hasta)
                print(f"  {anio}: {len(df)} días")
                if not df.empty:
                    partes.append(df)
                time.sleep(3)  # no saturar el servidor (la API gratuita limita pedidos por minuto)
            if not partes:
                print(f"[!] No llegaron datos para la zona {punto['zona']}.")
                continue
            serie = pd.concat(partes, ignore_index=True).drop_duplicates("fecha").sort_values("fecha")
            # Los últimos días pueden llegar vacíos si todavía no se publicaron: se descartan
            variables = cfg["variables_diarias"]
            con_dato = serie[variables].notna().any(axis=1)
            serie = serie.loc[: con_dato[con_dato].index.max()]
            serie.to_csv(archivo, index=False)
            print(f"  Guardado en {archivo.relative_to(RAIZ)} ({len(serie)} días, "
                  f"{serie['fecha'].min():%Y-%m-%d} a {serie['fecha'].max():%Y-%m-%d})")
        serie["zona"] = punto["zona"]
        serie["lat"] = punto["lat"]
        serie["lon"] = punto["lon"]
        todas.append(serie)

    if todas:
        combinado = pd.concat(todas, ignore_index=True)
        combinado.to_csv(SALIDA / "clima_todas.csv", index=False)
        print(f"\nResumen: {len(combinado):,} filas de {len(todas)} puntos en data/raw/clima/clima_todas.csv")
        # Control rápido: lluvia anual promedio por zona (en el Delta debería rondar 900-1.200 mm)
        anual = (combinado.assign(anio=combinado["fecha"].dt.year)
                 .groupby(["zona", "anio"])["precipitation_sum"].sum(min_count=1).unstack("zona"))
        print("\nLluvia anual (mm) por zona:")
        print(anual.round(0))
        if FUENTE:
            print("\nModelo usado para cada variable:")
            for var, modelo in FUENTE.items():
                print(f"  {var}: {modelo}")
        print("\nDías sin dato por variable:")
        print(combinado.isna().sum())


if __name__ == "__main__":
    main()
