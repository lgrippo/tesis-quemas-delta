"""
Ingesta de focos de calor VIIRS (NASA FIRMS) para el Delta del Paraná.

Uso (desde la carpeta raíz del proyecto, con el entorno activado):
    python src/ingesta/firms.py

Lee la clave desde .env (FIRMS_MAP_KEY) y los parámetros desde config.yaml.
Salidas:
    data/raw/firms/focos_viirs_delta.csv   todos los focos descargados
    reports/figures/focos_por_mes.png      serie mensual para el análisis exploratorio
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
SALIDA_FIGURAS = RAIZ / "reports" / "figures"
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
                    "Copiá este mensaje y compartilo para revisarlo."
                )
            if respuesta.ok:
                break
            print(f"  reintento {intento + 1} para {actual}: HTTP {respuesta.status_code}")
            respuesta = None
            time.sleep(5)

        n = 0
        if respuesta is not None:
            texto = respuesta.text.strip()
            if texto.lower().startswith("invalid"):
                sys.exit(f"La API rechazó el pedido: {texto[:200]}\nRevisá la MAP_KEY en .env")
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


def main():
    load_dotenv(RAIZ / ".env")
    key = os.getenv("FIRMS_MAP_KEY")
    if not key or key == "pega_tu_clave_aca":
        sys.exit("Falta la clave: copiá .env.example como .env y completá FIRMS_MAP_KEY.")

    cfg = cargar_config()
    area = ",".join(str(v) for v in cfg["area_estudio"]["bbox"])
    p_firms = cfg["firms"]
    inicio = date.fromisoformat(cfg["periodo"]["inicio"])
    fin = date.fromisoformat(cfg["periodo"]["fin"]) if cfg["periodo"]["fin"] else date.today()

    print("Descargando datos históricos (procesamiento estándar)...")
    historico = descargar(key, p_firms["fuente_historica"], area, p_firms["dias_por_pedido"], inicio, fin)
    if historico.empty:
        sys.exit("No llegaron datos históricos. Revisá la clave o el área.")

    ultima = pd.to_datetime(historico["acq_date"]).max().date()
    print(f"\nÚltima fecha consolidada: {ultima}. Completando con datos recientes (NRT)...")
    reciente = descargar(key, p_firms["fuente_reciente"], area, p_firms["dias_por_pedido"],
                         ultima + timedelta(days=1), fin)

    focos = pd.concat([historico, reciente], ignore_index=True)
    focos["acq_date"] = pd.to_datetime(focos["acq_date"])
    if p_firms.get("descartar_baja_confianza") and "confidence" in focos.columns:
        focos = focos[focos["confidence"].astype(str).str.lower() != "l"]
    focos = focos.drop_duplicates(subset=["latitude", "longitude", "acq_date", "acq_time"])

    SALIDA_DATOS.mkdir(parents=True, exist_ok=True)
    archivo = SALIDA_DATOS / "focos_viirs_delta.csv"
    focos.to_csv(archivo, index=False)

    por_anio = focos.groupby(focos["acq_date"].dt.year).size().rename("focos")
    por_mes = focos.groupby(focos["acq_date"].dt.month).size().rename("focos")
    print("\n=== Focos por año ===")
    print(por_anio.to_string())
    print("\n=== Focos por mes (todos los años) ===")
    print(por_mes.to_string())
    print(f"\nTotal: {len(focos):,} focos guardados en {archivo.relative_to(RAIZ)}")

    import matplotlib.pyplot as plt

    SALIDA_FIGURAS.mkdir(parents=True, exist_ok=True)
    serie = focos.set_index("acq_date").resample("MS").size()
    ax = serie.plot(figsize=(11, 4), color="#c0392b")
    ax.set_title("Focos de calor VIIRS por mes — Delta del Paraná")
    ax.set_ylabel("Focos por mes")
    ax.set_xlabel("")
    plt.tight_layout()
    figura = SALIDA_FIGURAS / "focos_por_mes.png"
    plt.savefig(figura, dpi=150)
    print(f"Gráfico guardado en {figura.relative_to(RAIZ)}")


if __name__ == "__main__":
    main()
