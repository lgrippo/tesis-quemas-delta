"""
Ingesta de focos de calor VIIRS (NASA FIRMS) para el Delta del Paraná.

Uso (desde la carpeta raíz del proyecto, con el entorno activado):
    python src/ingesta/firms.py            descarga los satélites que falten
    python src/ingesta/firms.py --forzar   vuelve a descargar todos

Lee la clave desde .env (FIRMS_MAP_KEY) y los parámetros desde config.yaml.
Salidas (una por satélite, datos crudos sin filtrar):
    data/raw/firms/focos_viirs_snpp.csv
    data/raw/firms/focos_viirs_noaa20.csv
"""

import os
import sys
import time
from datetime import date, timedelta
from io import StringIO
from pathlib import Path

import pandas as pd
import requests
import yaml
from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parents[2]
SALIDA_DATOS = RAIZ / "data" / "raw" / "firms"
URL = "https://firms.modaps.eosdis.nasa.gov/api/area/csv/{key}/{fuente}/{area}/{dias}/{fecha}"


def cargar_config() -> dict:
    with open(RAIZ / "config.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def descargar(key: str, fuente: str, area: str, dias: int, desde: date, hasta: date) -> pd.DataFrame:
    """Descarga en bloques de `dias` días entre `desde` y `hasta`."""
    partes = []
    actual = desde
    while actual <= hasta:
        url = URL.format(key=key, fuente=fuente, area=area, dias=dias, fecha=actual.isoformat())
        respuesta = None
        for intento in range(3):
            try:
                respuesta = requests.get(url, timeout=60)
            except requests.RequestException as e:
                print(f"  reintento {intento + 1} para {actual}: {e}")
                respuesta = None
                time.sleep(5)
                continue
            if 400 <= respuesta.status_code < 500:
                # Error del pedido (clave, fuente, rango de días...): reintentar no sirve.
                sys.exit(
                    f"La API rechazó el pedido (HTTP {respuesta.status_code}).\n"
                    f"Respuesta del servidor: {respuesta.text.strip()[:300]}\n"
                    "Copiá este mensaje y compartilo para revisarlo (reemplazá tu clave por XXXX)."
                )
            if respuesta.ok:
                break
            print(f"  reintento {intento + 1} para {actual}: HTTP {respuesta.status_code}")
            respuesta = None
            time.sleep(5)

        n = 0
        if respuesta is not None:
            texto = respuesta.text.strip()
            if texto:
                df = pd.read_csv(StringIO(texto))
                n = len(df)
                if n:
                    partes.append(df)
        else:
            print(f"  [!] no se pudo descargar el bloque que empieza el {actual}")

        print(f"  {fuente} {actual}: {n} focos")
        actual += timedelta(days=dias)
        time.sleep(0.5)  # respeta el límite de la API

    return pd.concat(partes, ignore_index=True) if partes else pd.DataFrame()


def descargar_satelite(key: str, sat: dict, area: str, dias: int, fin: date) -> pd.DataFrame:
    """Histórico consolidado (SP) + últimos meses casi en tiempo real (NRT)."""
    inicio = date.fromisoformat(sat["inicio"])
    print(f"\n=== {sat['nombre'].upper()}: datos históricos ({sat['historica']}) ===")
    historico = descargar(key, sat["historica"], area, dias, inicio, fin)

    desde_nrt = inicio
    if not historico.empty:
        desde_nrt = pd.to_datetime(historico["acq_date"]).max().date() + timedelta(days=1)
    print(f"\n=== {sat['nombre'].upper()}: datos recientes ({sat['reciente']}) desde {desde_nrt} ===")
    reciente = descargar(key, sat["reciente"], area, dias, desde_nrt, fin)

    focos = pd.concat([historico, reciente], ignore_index=True)
    if focos.empty:
        return focos
    return focos.drop_duplicates(subset=["latitude", "longitude", "acq_date", "acq_time"])


def resumir(focos: pd.DataFrame, nombre: str) -> None:
    fechas = pd.to_datetime(focos["acq_date"])
    print(f"\n--- Focos por año ({nombre}) ---")
    print(fechas.dt.year.value_counts().sort_index().to_string())
    print(f"Total: {len(focos):,}")


def main():
    forzar = "--forzar" in sys.argv
    load_dotenv(RAIZ / ".env")
    key = os.getenv("FIRMS_MAP_KEY")
    if not key or key == "pega_tu_clave_aca":
        sys.exit("Falta la clave: copiá .env.example como .env y completá FIRMS_MAP_KEY.")

    cfg = cargar_config()
    area = ",".join(str(v) for v in cfg["area_estudio"]["bbox"])
    dias = cfg["firms"]["dias_por_pedido"]
    fin = date.fromisoformat(cfg["periodo"]["fin"]) if cfg["periodo"]["fin"] else date.today()
    SALIDA_DATOS.mkdir(parents=True, exist_ok=True)

    for sat in cfg["firms"]["satelites"]:
        archivo = SALIDA_DATOS / f"focos_viirs_{sat['nombre']}.csv"
        if archivo.exists() and not forzar:
            print(f"{archivo.relative_to(RAIZ)} ya existe: se omite (usá --forzar para rehacerlo).")
            continue
        focos = descargar_satelite(key, sat, area, dias, fin)
        if focos.empty:
            print(f"[!] No llegaron datos para {sat['nombre']}.")
            continue
        focos.to_csv(archivo, index=False)
        resumir(focos, sat["nombre"])
        print(f"Guardado en {archivo.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
