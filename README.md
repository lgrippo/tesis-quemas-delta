# Riesgo de quemas en el Delta del Paraná

Tesis de la Maestría en Explotación de Datos y Gestión del Conocimiento (Universidad Austral).
**Autora:** Luisina M. Grippo

Modelo predictivo del riesgo de ocurrencia de quemas en el Delta del Paraná a partir de
datos satelitales (NASA FIRMS, Sentinel-2), climáticos, hidrológicos (altura del río Paraná)
e indicadores de actividad humana (cobertura del suelo, ganadería, accesibilidad).

## Estructura

```
data/raw/         datos tal como se descargan (no se editan nunca)
data/interim/     datos limpios e intermedios
data/processed/   tabla final celda × semana para modelar
notebooks/        exploración (lo que funciona se pasa a src/)
src/ingesta/      un script de descarga por fuente
src/procesamiento/ grilla, cruce de fuentes, variables
src/modelos/      entrenamiento, validación, interpretabilidad
src/app/          prototipo del mapa de riesgo
reports/figures/  gráficos para la tesis
docs/             plan de tesis, notas de reuniones
config.yaml       parámetros del proyecto (área, fechas, grilla)
```

## Puesta en marcha

```bash
# 1. Crear y activar el entorno virtual
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Configurar la clave de FIRMS
#    Copiar .env.example como .env y pegar la MAP_KEY
```

## Descarga de datos

| Fuente | Script | Estado |
|---|---|---|
| Focos de calor VIIRS S-NPP y NOAA-20 (NASA FIRMS) | `python src/ingesta/firms.py` | Listo |
| Altura del río Paraná (INA) | `python src/ingesta/rio.py` | Listo |
| Clima (ERA5-Land / ERA5 vía Open-Meteo) | `python src/ingesta/clima.py` | Listo |
| Cobertura del suelo (MapBiomas Argentina) | `src/ingesta/mapbiomas.py` | Pendiente |
| Existencias y movimientos bovinos (SENASA) | `src/ingesta/senasa.py` | Pendiente |

## Exploración

| Notebook | Contenido |
|---|---|
| `notebooks/01_eda_focos.ipynb` | Limpieza, recorte al área de estudio y exploración de los focos |
| `notebooks/02_rio_vs_focos.ipynb` | Relación entre la altura del río y la cantidad de focos |
| `notebooks/03_clima_vs_focos.ipynb` | Relación entre clima, río y focos por temporada |
| `notebooks/04_practica_gee.ipynb` | Primeros pasos con Google Earth Engine e imágenes Sentinel-2 (práctica) |

## Documentación

Toda la documentación está en [`docs/`](docs/README.md): bitácora de trabajo, diccionario de datos, registro de decisiones y guía del código.

## Reglas del proyecto

1. `data/raw/` no se edita a mano: si algo falla, se regenera desde los scripts.
2. Los notebooks son para explorar; el código definitivo vive en `src/`.
3. Las claves van en `.env`, que no se sube a GitHub.

## Uso de herramientas de inteligencia artificial

En este trabajo utilizo un asistente de inteligencia artificial (Claude, de Anthropic) como apoyo.
Lo declaro para que quede claro qué parte hizo la herramienta y qué parte hice yo.

**Qué hizo el asistente**

- Escribió la mayor parte del código de los scripts de descarga (`src/ingesta/`) y de los notebooks 01 a 04, siguiendo las decisiones que tomé en cada paso.
- Redactó la documentación de `docs/` a partir de lo que fuimos trabajando, y yo la revisé.
- Me explicó los conceptos técnicos (de estadística, de programación y de imágenes satelitales) que necesitaba aprender.

**Qué hice yo**

- Definí el tema, las preguntas de investigación y el enfoque del trabajo.
- Tomé las decisiones metodológicas, que están registradas con su justificación en `docs/decisiones.md`.
- Ejecuté el código y revisé los resultados paso a paso. Las observaciones de los notebooks surgen de mi interpretación de esos resultados.
- Soy responsable del contenido final y de poder explicarlo y defenderlo.

**Cómo trabajo a partir de ahora**

Desde el notebook 05 en adelante, el código lo escribo yo. El asistente me indica qué hay que hacer, revisa lo que escribo y me orienta cuando me trabo.
El objetivo es aprender a programar estos análisis por mi cuenta.
