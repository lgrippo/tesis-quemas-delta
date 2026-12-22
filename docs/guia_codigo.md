# Guía del código

Explicación en lenguaje simple de lo que hace cada parte del proyecto, para entenderlo y poder exponerlo. No hace falta memorizar la sintaxis de Python: lo importante es poder explicar **qué hace cada paso y por qué**.

Cada sección termina con **"Cómo explicarlo en la defensa"**: una o dos frases para usar en la presentación.

---

## 1. Conceptos básicos

| Concepto | Qué es | Analogía |
|---|---|---|
| **Script** (`.py`) | Archivo con instrucciones que la computadora ejecuta de principio a fin | Una receta que se sigue paso a paso |
| **Notebook** (`.ipynb`) | Documento que mezcla texto, código y resultados (tablas, gráficos), ejecutado por celdas | Un cuaderno de laboratorio |
| **Librería** | Código ya escrito por otros que se reutiliza (`pandas`, `geopandas`, `requests`) | Herramientas de una caja: no fabricás el martillo, lo usás |
| **Entorno virtual** (`.venv`) | Carpeta con las librerías del proyecto, aislada del resto de la computadora | Una caja de herramientas propia de este proyecto |
| **API** | Servicio web al que un programa le pide datos con una dirección (URL) | Un mostrador donde pedís algo y te lo entregan |
| **CSV** | Tabla en texto plano: cada línea es una fila, las columnas separadas por comas | Una planilla de Excel guardada como texto |
| **DataFrame** | Tabla en memoria con la que trabaja `pandas` (filas y columnas con nombre) | La planilla abierta, lista para filtrar y sumar |
| **GeoDataFrame** | DataFrame que además sabe dónde está cada fila en el mapa | Una planilla donde cada fila es un punto en el mapa |
| **GeoJSON** | Archivo de texto que describe formas geográficas (puntos, polígonos) | Un dibujo del contorno del Delta en coordenadas |
| **Git / commit / push** | Git guarda versiones del proyecto; un commit es una "foto" con descripción; push la sube a GitHub | Guardar versiones de un documento con nombre y fecha, y subirlas a la nube |

---

## 2. Organización del proyecto

```
config.yaml        ← parámetros (área, fechas, satélites). Se cambian acá, no en el código
src/ingesta/       ← scripts que DESCARGAN datos
data/raw/          ← datos tal cual llegan (no se tocan)
notebooks/         ← exploración: limpieza, gráficos, primeras conclusiones
data/interim/      ← datos limpios intermedios
reports/figures/   ← gráficos para la tesis
docs/              ← esta documentación
```

**Idea central:** el flujo va siempre en una dirección — *descargar → guardar crudo → limpiar → analizar*. Si algo sale mal en un paso, se rehace desde el anterior sin perder nada.

**Cómo explicarlo en la defensa:** "Organicé el proyecto para que sea reproducible: los datos crudos nunca se modifican, los parámetros están separados del código y cada etapa genera archivos que alimentan la siguiente."

---

## 3. `src/ingesta/firms.py` — descarga de focos de calor

**Qué hace:** le pide a la NASA, satélite por satélite, todos los focos detectados dentro del rectángulo del Delta desde 2012 hasta hoy, y los guarda en un CSV por satélite.

**Paso a paso:**

1. **Lee la clave y la configuración.** La clave de FIRMS está en `.env` (privada, no se sube a GitHub). El área, las fechas y los satélites están en `config.yaml`.
2. **Recorre los satélites** (S-NPP y NOAA-20). Si el archivo de un satélite ya existe, lo saltea: así no se vuelve a descargar lo que ya está.
3. **Pide los datos de a 5 días.** La API solo acepta consultas de 1 a 5 días, así que el script avanza de 5 en 5 días desde la fecha de inicio hasta hoy: unas 1.100 consultas por satélite.
4. **Arma la dirección (URL) de cada consulta** con la clave, el producto, el área, los días y la fecha. Ejemplo (con la clave oculta):
   `.../api/area/csv/XXXX/VIIRS_SNPP_SP/-61.0,-34.5,-58.2,-31.9/5/2020-08-15`
5. **Maneja errores.** Si la conexión falla, reintenta hasta 3 veces. Si la NASA rechaza el pedido (error 400), se detiene y muestra el motivo, porque reintentar no lo arregla.
6. **Combina dos productos.** Primero descarga el histórico consolidado (SP), que llega hasta unos meses atrás; después completa los meses más recientes con el producto de tiempo casi real (NRT).
7. **Elimina duplicados** (misma ubicación, fecha y hora) y guarda el CSV en `data/raw/firms/`.

**Librerías que usa:** `requests` (hace los pedidos web), `pandas` (arma y guarda la tabla), `yaml` (lee la configuración), `dotenv` (lee la clave).

**Cómo explicarlo en la defensa:** "Automaticé la descarga de los focos de calor del sensor VIIRS desde la API de la NASA, para dos satélites, en consultas de cinco días. El proceso es reproducible: cualquiera con una clave gratuita obtiene los mismos datos corriendo un solo comando."

---

## 4. `notebooks/01_eda_focos.ipynb` — exploración de los focos

EDA significa *Exploratory Data Analysis*: análisis exploratorio, la etapa en la que se conocen los datos antes de modelar.

| Sección | Qué hace | Por qué |
|---|---|---|
| 1. Carga | Lee los CSV de cada satélite y los une en una sola tabla, con una columna que indica el satélite | Trabajar con todos los focos juntos |
| 2. Limpieza | Descarta focos de baja confianza y los que la NASA clasifica como fuentes fijas (industrias) o costa afuera | No son quemas de vegetación: inflarían los conteos ([D-007](decisiones.md#d-007)) |
| 3. Recorte | Convierte cada foco en un punto del mapa y se queda con los que caen dentro del polígono del Delta | El rectángulo de descarga incluye campos y ciudades fuera de las islas |
| 4. Por año | Cuenta focos por año y satélite | Ver la variación entre años (bajante vs. años normales) |
| 5. Serie mensual | Gráfico de focos por mes para cada satélite | Detectar huecos de datos y comparar satélites |
| 6. Estacionalidad | Mapa de calor año × mes | Ver en qué meses se concentran las quemas |
| 7. Mapa | Densidad de focos sobre el polígono | Ver qué zonas del Delta se queman más |
| 8. Guardado | Guarda los focos limpios y recortados en `data/interim/focos_delta.csv` | Insumo para la próxima etapa (grilla y variables) |

**La operación clave — el recorte espacial:** cada foco tiene latitud y longitud. `geopandas` los convierte en puntos y, con la función `within` ("dentro de"), pregunta para cada punto si está adentro del polígono. Se conservan solo los que responden "sí".

**Cómo explicarlo en la defensa:** "Limpié los datos eliminando detecciones que no corresponden a quemas de vegetación, como fuentes industriales fijas, y los recorté al área de estudio con una operación espacial. Eso redujo los 158 mil focos iniciales a unos 90 mil focos de vegetación dentro del Delta."

---

## 5. `src/ingesta/rio.py` — descarga de la altura del río

**Qué hace:** le pide al INA la altura diaria del Paraná en 6 estaciones de Prefectura (dos por zona del Delta), desde 2012 hasta hoy, y guarda un CSV por estación y uno con todas juntas.

**Paso a paso:**
1. **Lee la lista de estaciones** de `config.yaml`. Cada estación tiene un número de serie (`series_id`) que identifica sus mediciones en el INA.
2. **Pide los datos año por año**, para que cada consulta sea liviana: unas 15 consultas por estación.
3. **Convierte la respuesta en una tabla** de dos columnas: fecha y altura en metros.
4. **Guarda un archivo por estación** y, al final, uno combinado con la estación y la zona de cada medición.
5. Si un archivo ya existe, no lo vuelve a descargar (igual que `firms.py`).

**Cómo se eligieron las estaciones:** primero se descargó el listado completo de series del INA (`series_ina.geojson`) y se filtraron las que están sobre el Paraná en el Delta. Se eligieron las de Prefectura porque tienen datos continuos desde antes de 2012 ([D-010](decisiones.md#d-010)).

**Diferencia con FIRMS:** el INA no pide clave y entrega los datos por estación (un punto fijo), mientras que FIRMS entrega focos en cualquier lugar del mapa.

**Cómo explicarlo en la defensa:** "La altura del río la obtuve de la API pública del Instituto Nacional del Agua, con registros diarios de seis estaciones de Prefectura distribuidas a lo largo del Delta, para poder relacionar el nivel del río con la ocurrencia de focos en cada zona."

## 6. `src/ingesta/clima.py` — descarga de datos climáticos

**Qué hace:** le pide a Open-Meteo el clima diario de ERA5-Land (lluvia, temperatura, humedad, viento y evapotranspiración) en 3 puntos del Delta, uno por zona, desde 2012 hasta hace 6 días. Guarda un CSV por zona y uno con todas juntas.

**Conceptos nuevos:**
- **Reanálisis:** combina todas las observaciones disponibles (estaciones, satélites, globos) con un modelo físico de la atmósfera, y produce datos completos para cualquier punto del mapa. Por eso sirve en las islas, donde no hay estaciones.
- **ERA5-Land:** el reanálisis de Copernicus (Unión Europea) para superficies terrestres, con celdas de ~11 km.
- **Demora de publicación:** ERA5-Land tarda unos 5 días en publicarse. El script descarga hasta hoy menos 6 días.

**Paso a paso:**
1. **Lee de `config.yaml`** los puntos, las variables y la fecha de inicio. Para agregar una variable o un punto se cambia el config, no el script.
2. **Pide los datos año por año** para cada punto, igual que `rio.py`.
3. **Convierte la respuesta en una tabla:** Open-Meteo devuelve un JSON con una lista de fechas y una lista por variable; pandas lo transforma directamente en columnas.
4. **Guarda un archivo por zona** y uno combinado con la zona y las coordenadas.
5. **Hace un control rápido:** muestra la lluvia anual por zona (en el Delta tendría que rondar los 900–1.200 mm) y cuántos días faltan por variable.

**Diferencia con `rio.py`:** el INA devuelve un CSV y Open-Meteo un JSON; además, acá el punto lo elegimos nosotros (cualquier coordenada) y no es una estación fija.

**Cómo explicarlo en la defensa:** "Las variables meteorológicas provienen del reanálisis ERA5-Land de Copernicus, que ofrece series diarias continuas en cualquier punto del territorio, incluidas las islas del Delta, donde no hay estaciones meteorológicas. Lo descargué con la API de Open-Meteo y tuve en cuenta su demora de publicación para no usar, al predecir, datos que todavía no estarían disponibles."

## 7. `notebooks/03_clima_vs_focos.ipynb` — ¿el clima explica lo que el río no?

**Qué hace:** pasa el clima diario a valores mensuales, lo junta con la anomalía del río y los focos (S-NPP), y compara cada temporada de quemas (julio a septiembre) año por año. Funciona solo: recalcula la anomalía del río en lugar de depender del notebook 02.

**Conceptos nuevos:**
- **Resumir según la variable:** la lluvia y la evapotranspiración se **suman** en el mes (importa el total); la temperatura, la humedad y el viento se **promedian** (importa un día típico).
- **Balance hídrico** = lluvia − evapotranspiración. Negativo: la vegetación se está secando.
- **Lluvia de los 3 meses previos:** suma móvil (`rolling(3).sum()`) corrida un mes (`shift(1)`) para no incluir el mes actual. Mide la humedad acumulada en el combustible antes de cada mes.
- **Temporada previa vs. temporada:** la lluvia de enero a junio indica cómo llega el paisaje a la temporada de quemas; la de julio a septiembre, qué pasa durante.
- **Correlación ≠ causa:** varias variables se mueven juntas (con poca lluvia también baja el río). Separar el aporte de cada una le corresponde al modelo (objetivo 4).

**Gráficos que genera:** `clima_temporadas.png` (barras por año: focos, río y lluvia previa) y `clima_rio_temporadas_dispersion.png` (cada punto una temporada, coloreado por la lluvia previa, con escala logarítmica para que 2020 no aplaste al resto).

**Cómo explicarlo en la defensa:** "La altura del río no explicaba por sí sola todos los años. Al incorporar el clima, comparé cada temporada de quemas con la lluvia acumulada en los meses previos, la temperatura y la humedad, y mostré que los años con más focos combinan río bajo y sequía previa. Por eso el modelo combina variables hidrológicas y meteorológicas."

## 8. `notebooks/04_practica_gee.ipynb` — primeros pasos en Google Earth Engine

**Qué hace:** es un notebook de práctica (Actividad 1, formación). Se conecta a Earth Engine, busca las imágenes de Sentinel-2 del Delta de un mes, filtra las nubladas, muestra una imagen en color verdadero, arma un compuesto mensual sin nubes y compara agosto de 2020 con agosto de 2024 en falso color.

**Conceptos nuevos:**
- **Imagen, colección y geometría:** una foto satelital con varias bandas; un conjunto de imágenes que se filtra; una forma en el mapa (el polígono del área de estudio).
- **Trabajo en el servidor:** Earth Engine no descarga las imágenes; los cálculos se hacen en los servidores de Google y solo vuelve el resultado que se pide (`.getInfo()` para un dato, `.getThumbURL()` para una miniatura).
- **Filtros:** `filterBounds` (por área), `filterDate` (por fecha; la fecha final no se incluye) y `filter(ee.Filter.lt(...))` (por una propiedad, como el porcentaje de nubes).
- **Compuesto mensual:** la mediana de todas las imágenes del mes, píxel por píxel. Elimina las nubes y cubre toda el área.
- **Color verdadero (B4, B3, B2) y falso color (B12, B8, B4):** en falso color, la vegetación se ve verde y las zonas quemadas o secas en tonos marrones o rojizos.

**Cómo explicarlo en la defensa:** "Las imágenes de Sentinel-2 las proceso en Google Earth Engine, que permite trabajar con años de imágenes satelitales sin descargarlas. Para cada mes armo un compuesto sin nubes tomando la mediana de todas las imágenes disponibles, y sobre ese compuesto calculo los índices de vegetación, agua y quema."

## 9. `notebooks/05_revision_tipo3_noviembre.ipynb` — revisión de las detecciones tipo 3 y de noviembre de 2026

Primer notebook escrito por Luisina (método nuevo). Responde dos dudas de la limpieza de focos.

| Paso | Qué hace | Funciones clave |
|---|---|---|
| 1 | Lee los focos de S-NPP y cuenta cuántos hay de cada tipo | `pd.read_csv`, `value_counts()` |
| 2 | Filtra los tipo 3 y resume su latitud y longitud | `tabla[tabla["type"] == 3]`, `describe()` |
| 3 | Redondea las coordenadas a 2 decimales (cuadrados de ~1 km) y cuenta focos por cuadrado | `round(2)`, `groupby([...]).size()`, `sort_values()` |
| 4 | Cuenta los cuadrados con menos de 5 focos (focos dispersos) | `conteo[conteo < 5]`, `len()`, `sum()` |
| 5 | Cuenta los focos dispersos por año | `groupby(...).transform("size")`, `.str[:4]` |
| 6 | Compara los focos de noviembre de 2026 por día en S-NPP y NOAA-20 | `.str.startswith("2026-11")`, `pd.DataFrame({...})` |

**Conceptos nuevos:**
- **Filtrar filas:** `tabla[condición]`, donde la condición es `tabla["columna"] == valor`. Con un solo `=` se guarda un valor; con `==` se compara.
- **KeyError:** pandas no encontró una columna con ese nombre. Suele pasar cuando se pone un valor entre corchetes en lugar de una condición.
- **Cuartiles (25 %, 50 %, 75 %):** si dos cuartiles son casi iguales, muchos valores están amontonados en el mismo lugar.
- **`size()` frente a `transform("size")`:** el primero arma una tabla resumen (una fila por grupo); el segundo le escribe a cada fila el tamaño de su grupo.
- **DtypeWarning:** aviso (no error) de que una columna tiene valores de distinto tipo; acá, la columna `version`.

## 10. `notebooks/06_ndvi_nbr_gee.ipynb` — NDVI y NBR con Sentinel-2

Escrito por Luisina (método nuevo). Calcula dos índices sobre compuestos mensuales y compara agosto de 2020 con agosto de 2024.

| Paso | Qué hace | Funciones clave |
|---|---|---|
| 1 | Se conecta a Earth Engine y carga el área de estudio (control: 14.730 km²) | `ee.Initialize`, `ee.Geometry`, `area()` |
| 2 | Arma el compuesto de agosto de 2020: mediana de las imágenes con menos de 60 % de nubes | `filterBounds`, `filterDate`, `ee.Filter.lt`, `median()`, `clip()` |
| 3 | Calcula el NDVI y lo muestra con una paleta | `normalizedDifference(["B8", "B4"])`, `visualize(palette=...)` |
| 4 | Calcula el NBR y lo muestra | `normalizedDifference(["B8", "B12"])` |
| 5 | Repite el compuesto y el NBR para agosto de 2024; verifica la cantidad de imágenes con un bucle | `for anio in [...]`, `f"{anio}-08-01"` |
| 6 | Calcula la superficie con NBR menor a −0,1 en cada año | `lt(-0.1)`, `ee.Image.pixelArea()`, `reduceRegion(ee.Reducer.sum())` |

**Conceptos nuevos:**
- **`normalizedDifference([A, B])`:** calcula (A − B) / (A + B). El orden de las bandas importa.
- **Paleta:** pinta cada punto según su valor, entre un mínimo y un máximo. Lo que queda por debajo del mínimo toma el primer color (por eso los ríos salen marrones en el NDVI).
- **Bucle `for`:** repite un bloque de código para cada valor de una lista.
- **f-string (`f"{anio}-08-01"`):** texto con "huecos" que se completan con el valor de una variable.
- **Comentarios (`#`):** texto que Python ignora; sirve para explicar el código a quien lo lee.
- **`reduceRegion`:** resume todos los puntos de una imagen en un número dentro de un área (por ejemplo, una suma).
- **En Python los decimales llevan punto** (`-0.1`), no coma.
