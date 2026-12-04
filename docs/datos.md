# Diccionario de datos

Estado de cada fuente: **Descargada**, **Pendiente**, **En evaluación**.

| Fuente | Archivo(s) | Estado |
|---|---|---|
| Focos de calor VIIRS S-NPP (NASA FIRMS) | `data/raw/firms/focos_viirs_snpp.csv` | Descargada |
| Focos de calor VIIRS NOAA-20 (NASA FIRMS) | `data/raw/firms/focos_viirs_noaa20.csv` | Descargada |
| Área de estudio | `data/raw/limites/area_estudio_provisoria.geojson` | Provisoria |
| Altura del río Paraná (INA) | `data/raw/rio/altura_*.csv` | Script listo, descarga pendiente |
| Clima (ERA5 / SMN) | `data/raw/clima/` | Pendiente |
| Cobertura del suelo (MapBiomas Argentina) | `data/raw/mapbiomas/` | Pendiente |
| Existencias y movimientos bovinos (SENASA) | `data/raw/senasa/` | Pendiente |

---

## Focos de calor VIIRS (NASA FIRMS)

- **Qué es:** cada fila es un píxel de 375 m en el que el satélite detectó una anomalía térmica (posible fuego) en una pasada.
- **Fuente:** API de área de FIRMS — https://firms.modaps.eosdis.nasa.gov/api/area/
- **Script:** `src/ingesta/firms.py` · **Parámetros:** `config.yaml` → `firms`
- **Rectángulo de descarga:** oeste −61.0, sur −34.5, este −58.2, norte −31.9 (más amplio que el Delta).
- **Período:** S-NPP desde 2012-01-20; NOAA-20 desde 2018.
- **Productos:** SP (procesamiento estándar, consolidado) + NRT (tiempo casi real) para los meses más recientes.

### Columnas

| Columna | Significado |
|---|---|
| `latitude`, `longitude` | Centro del píxel con la detección (grados decimales) |
| `acq_date` | Fecha de la pasada del satélite (UTC) |
| `acq_time` | Hora de la pasada (HHMM, UTC) |
| `bright_ti4`, `bright_ti5` | Temperatura de brillo en dos bandas infrarrojas (kelvin) |
| `scan`, `track` | Tamaño real del píxel (varía según el ángulo de observación) |
| `frp` | Potencia radiativa del fuego (MW): indica la intensidad |
| `confidence` | Confianza de la detección: `l` baja, `n` nominal, `h` alta |
| `satellite` | Satélite (`N` = S-NPP) |
| `daynight` | `D` día, `N` noche |
| `type` | Tipo: 0 vegetación, 1 volcán, 2 fuente fija, 3 costa afuera (solo en SP) |
| `version` | Versión del algoritmo de procesamiento |
| `satelite` | Agregada en el notebook: `snpp` o `noaa20` |

### Limpieza aplicada (notebook `01_eda_focos`)

| Paso | Regla | Decisión |
|---|---|---|
| 1 | Descartar `confidence = l` | [D-008](decisiones.md#d-008) |
| 2 | Conservar solo `type = 0` (o sin tipo, en NRT) | [D-007](decisiones.md#d-007) |
| 3 | Conservar solo los focos dentro del polígono del área de estudio | [D-006](decisiones.md#d-006) |

### Cantidades (solo S-NPP, al 2026-11-21)

| Etapa | Focos |
|---|---|
| Archivo crudo | 158.611 (tipo 0: 114.043 · tipo 2: 40.040 · tipo 3: 2.912 · sin tipo: 1.616) |
| Después de la limpieza | 115.659 |
| Dentro del área de estudio | 90.478 |

### Cantidades (S-NPP + NOAA-20, al 2026-11-23)

| Etapa | Focos |
|---|---|
| Archivos crudos | 289.118 (S-NPP 158.611 · NOAA-20 130.507) |
| Después de la limpieza | 212.856 |
| Dentro del área de estudio | 170.196 |

### Problemas conocidos

- **Huecos de datos** de S-NPP en plena temporada (p. ej. 31/07–09/08/2022; algunos días de 2024 y julio de 2026). NOAA-20 los cubre (verificado en agosto de 2022).
- **0 focos del 4 al 19/11/2026** en datos NRT: a verificar.
- **El archivo de S-NPP ya viene sin focos de baja confianza** (filtrados por una versión anterior del script).

### Salida procesada
- `data/interim/focos_delta.csv`: focos limpios y recortados al área de estudio, con la columna `satelite`.

---

## Área de estudio

- **Archivo:** `data/raw/limites/area_estudio_provisoria.geojson` (un polígono, coordenadas WGS84).
- **Origen:** trazado a mano siguiendo la planicie de islas entre Diamante y el Río de la Plata, ajustado a la densidad de focos 2012–2026.
- **Estado:** provisorio ([D-006](decisiones.md#d-006)). Reemplazar por capa oficial.
- **Se versiona en Git** (es liviano y define el proyecto), a diferencia del resto de `data/`.

---

## Altura del río Paraná (INA)

- **Qué es:** altura hidrométrica diaria (en metros, respecto del cero de cada escala) medida por Prefectura Naval.
- **Fuente:** API del Sistema de Alerta Hidrológico del INA — `https://alerta.ina.gob.ar/a5` (sin clave). Variable 2 = "Altura hidrométrica".
- **Script:** `src/ingesta/rio.py` · **Parámetros:** `config.yaml` → `rio`
- **Listado de todas las series disponibles:** `data/raw/rio/series_ina.geojson` (descargado el 2026-11-26).
- **Período:** desde 2012-01-01.

| Estación | series_id | Zona del Delta |
|---|---|---|
| Diamante | 31 | Superior |
| Rosario | 34 | Superior |
| San Nicolás | 36 | Medio |
| San Pedro | 38 | Medio |
| Ibicuy | 45 | Inferior |
| Zárate | 40 | Inferior |

### Columnas
| Columna | Significado |
|---|---|
| `fecha` | Fecha y hora de la medición (UTC) |
| `altura_m` | Altura del río en metros |
| `estacion`, `zona` | Agregadas en `altura_todas.csv` |

### A tener en cuenta
- Cada estación tiene su propio "cero" de escala: las alturas de distintas estaciones no se comparan directamente entre sí; se compara cada estación con su propia historia.

## Clima diario (ERA5-Land y ERA5 vía Open-Meteo)

- **Qué es:** variables meteorológicas diarias del reanálisis ERA5-Land de Copernicus (~11 km).
- **Fuente:** API histórica de Open-Meteo — `https://archive-api.open-meteo.com/v1/archive` (sin clave), con `models=era5_land,era5`. Cada variable sale de ERA5-Land si la tiene y, si no, de ERA5 (~25 km): lluvia, viento y evapotranspiración vienen de ERA5.
- **Script:** `src/ingesta/clima.py` · **Parámetros:** `config.yaml` → `clima` · **Decisión:** [D-014](decisiones.md#d-014)
- **Período:** desde 2012-01-01 hasta la fecha de descarga menos 6 días (demora de publicación).
- **Puntos (centro de los focos de cada zona):**

| Zona | Latitud | Longitud |
|---|---|---|
| Superior | −32,72 | −60,47 |
| Medio | −33,30 | −59,93 |
| Inferior | −33,84 | −59,10 |

### Columnas
| Columna | Significado | Unidad |
|---|---|---|
| `fecha` | Día (hora de Argentina) | — |
| `precipitation_sum` | Lluvia del día | mm |
| `temperature_2m_max` / `temperature_2m_mean` | Temperatura máxima / media a 2 m | °C |
| `relative_humidity_2m_min` / `relative_humidity_2m_mean` | Humedad relativa mínima / media | % |
| `wind_speed_10m_max` | Viento máximo a 10 m | km/h |
| `et0_fao_evapotranspiration` | Evapotranspiración de referencia (agua que "pide" la atmósfera) | mm |
| `zona`, `lat`, `lon` | Agregadas en `clima_todas.csv` | — |

### A tener en cuenta
- Es un dato modelado, no medido: representa el promedio de una celda de ~11 km, no un punto exacto.
- Pendiente: comparar con una estación del SMN para validar.

