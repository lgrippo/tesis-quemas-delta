# Registro de decisiones

Cada decisión tiene: contexto, qué se decidió, por qué, alternativas consideradas y estado.
Estados: **Vigente**, **Provisoria** (a revisar), **Reemplazada**.

| ID | Decisión | Estado |
|---|---|---|
| [D-001](#d-001) | Tema: predicción del riesgo de quemas en el Delta del Paraná | Vigente |
| [D-002](#d-002) | El componente humano se modela con variables indirectas (proxies) | Vigente |
| [D-003](#d-003) | Descarga de FIRMS en bloques de 5 días | Vigente |
| [D-004](#d-004) | Fuente principal: VIIRS 375 m (procesamiento estándar + tiempo casi real) | Vigente |
| [D-005](#d-005) | Sumar el satélite NOAA-20 para cubrir huecos de S-NPP | Vigente |
| [D-006](#d-006) | Área de estudio: polígono provisorio trazado a mano | Provisoria (capa oficial pedida) |
| [D-007](#d-007) | Descartar las fuentes fijas por ubicación; conservar los tipo 3 dispersos | Vigente (actualizada el 18/12) |
| [D-008](#d-008) | Descartar detecciones de baja confianza | Vigente |
| [D-009](#d-009) | Los datos crudos no se modifican; la limpieza va en el procesamiento | Vigente |
| [D-010](#d-010) | Altura del río: 6 estaciones de Prefectura (INA), 2 por zona del Delta | Vigente |
| [D-011](#d-011) | Altura del río: promediar por día y comparar cada estación con su propia historia | Vigente |
| [D-012](#d-012) | Contar los focos de un solo satélite (S-NPP) para comparar años | Vigente (a revisar: fin de S-NPP, D-017) |
| [D-013](#d-013) | Qué predice el modelo: al menos un foco en la semana siguiente | Vigente |
| [D-014](#d-014) | Clima: ERA5-Land a través de Open-Meteo | Vigente |
| [D-015](#d-015) | Usar solo períodos completos (meses o semanas) | Vigente |
| [D-016](#d-016) | Google Earth Engine: proyecto no comercial en el plan Comunidad | Vigente |
| [D-017](#d-017) | Fin de S-NPP (02/11/2026): planificar la transición a NOAA-20 | Provisoria (se define el 05/01) |

---

## D-001
**Tema: predicción del riesgo de quemas en el Delta del Paraná** · 2026-11-17 · Vigente

- **Contexto:** el tema anterior (tendencias de productos tecnológicos) no tenía proyección. Se buscaba un tema con datos abiertos y abundantes, que permitiera recorrer un proyecto de ciencia de datos de punta a punta.
- **Decisión:** modelar la probabilidad de ocurrencia de quemas por zona y semana combinando datos satelitales, climáticos, hidrológicos y de actividad humana.
- **Por qué:** los trabajos existentes sobre el Delta son descriptivos (cuánto se quemó); no hay un modelo predictivo. Hay más de 10 años de datos satelitales gratuitos.
- **Alternativas:** precios de supermercados (SEPA), demanda eléctrica, movilidad en bicicleta, votaciones del Congreso.

## D-002
**El componente humano se modela con variables indirectas** · 2026-11-17 · Vigente

- **Contexto:** la mayoría de las quemas son de origen humano; la decisión de una persona de prender fuego no es observable.
- **Decisión:** el modelo estima la probabilidad de que aparezcan focos (no la decisión individual), usando proxies de actividad humana: historial de quemas, accesibilidad, uso del suelo, ganadería, estacionalidad.
- **Por qué:** el comportamiento humano deja patrones en el espacio y el tiempo. Los modelos de referencia de peligro de incendio incluyen variables de actividad humana.
- **Consecuencia:** la limitación se declara explícitamente en la tesis.

## D-003
**Descarga de FIRMS en bloques de 5 días** · 2026-11-19 · Vigente

- **Contexto:** la primera descarga, con bloques de 10 días, devolvió error HTTP 400 (pedido rechazado) en todas las consultas.
- **Decisión:** pedir bloques de 5 días (`dias_por_pedido: 5` en `config.yaml`).
- **Por qué:** con 5 días la API respondió correctamente.
- **Consecuencia:** el doble de consultas (~1.100 por satélite); la descarga tarda 20–30 minutos.

## D-004
**Fuente principal: VIIRS 375 m** · 2026-11-18 · Vigente

- **Decisión:** usar focos del sensor VIIRS (375 m de resolución), combinando el producto de procesamiento estándar (SP, consolidado, llega hasta ~3–4 meses atrás) con el de tiempo casi real (NRT) para los meses recientes.
- **Por qué:** mejor resolución que MODIS (1 km), datos desde enero de 2012.
- **Alternativa:** MODIS (disponible desde 2000, pero con menor resolución). Podría sumarse si se quiere extender la serie hacia atrás.

## D-005
**Sumar NOAA-20** · 2026-11-21 · Vigente

- **Contexto:** la serie de S-NPP tiene huecos sin datos en plena temporada de quemas (p. ej. 31/07–09/08/2022).
- **Decisión:** descargar también VIIRS de NOAA-20 (mismo sensor, otro satélite, desde 2018).
- **Por qué:** cubrir los huecos y tener más observaciones por día.
- **Consecuencia:** un mismo fuego puede aparecer dos veces (los satélites pasan con ~50 minutos de diferencia). No afecta a la variable objetivo, que será "hubo al menos un foco en la celda y semana".

## D-006
**Área de estudio: polígono provisorio** · 2026-11-21 · Provisoria

- **Contexto:** no se encontró un enlace de descarga directa del polígono oficial de la ecorregión Delta e Islas del Paraná.
- **Decisión:** trazar a mano un polígono que sigue la planicie de islas desde Diamante hasta el Río de la Plata, ajustado visualmente a la densidad de focos 2012–2026 (`data/raw/limites/area_estudio_provisoria.geojson`).
- **Por qué:** permite avanzar con la exploración. El notebook lee el polígono desde `config.yaml`, así que reemplazarlo no requiere cambiar código.
- **A revisar:** reemplazar por la capa oficial (ecorregión de Burkart et al. 1999 o área PIECAS-DP) y validar con el director.
- **Actualización (2026-12-17):**
  - La ecorregión "Delta e Islas del Paraná" (Burkart et al., 1999) se descarta: incluye toda la planicie del Paraná y del Paraguay hacia el norte, no solo el Delta.
  - En el geoportal del Ministerio de Ambiente (Centro de Información Ambiental, sección Agua → Humedales) solo se pueden descargar los sitios Ramsar, que cubren una parte del Delta. Las capas del Inventario Nacional de Humedales no están disponibles para descarga.
  - La delimitación de referencia en la bibliografía es la Región del Delta del Paraná de Malvárez (1999), de unos 17.500 km² desde el sur de Diamante hasta el Río de la Plata (Kandus y Quintana, 2018). No está publicada para descarga.
  - **Decisión:** se mantiene el polígono provisorio, que sigue esa misma región (14.730 km², algo menor porque se ajustó a la zona con focos). En paralelo se pide la capa al grupo de Kandus (UNSAM) y al INA, y se consulta a Andrés. Si llega antes de armar la grilla (enero), se reemplaza.

## D-007
**Descartar detecciones tipo 2 y tipo 3** · 2026-11-21 · Vigente (tipo 3 a revisar)

- **Contexto:** FIRMS clasifica cada detección consolidada: 0 = presunto fuego de vegetación, 1 = volcán, 2 = otra fuente fija, 3 = costa afuera.
- **Evidencia:** las 35.161 detecciones tipo 2 dentro del Delta se concentran en 19 celdas de ~1 km, con 2.000–3.000 por año, constantes con o sin sequía: son fuentes industriales, no quemas.
- **Decisión:** conservar solo tipo 0. Los datos recientes (NRT) no traen esta clasificación y se conservan.
- **A revisar:** las 2.547 detecciones tipo 3 dentro del Delta ("costa afuera" en un río es raro): verificar su ubicación antes de dar por bueno el descarte.
- **Actualización (2026-12-18, notebook 05):** se revisaron las 2.912 detecciones tipo 3 de S-NPP del área descargada.
  - **Casi la mitad son fuentes fijas:** 1.411 caen en un área de unos 2 km cerca de San Nicolás (−33,36° / −60,15°). Hay otros dos amontonamientos menores cerca de Villa Constitución (−33,25° / −60,28°, 104 detecciones) y de Campana-Zárate (−34,15° / −58,95°, 34). Son zonas con industria a orillas del río.
  - **El resto se comporta como quemas reales:** 1.097 detecciones (38 %) están dispersas en 744 cuadrados de ~1 km con menos de 5 detecciones cada uno. Siguen el patrón de las quemas: 558 en 2020, 213 en 2022, 109 en 2021 y casi ninguna en los años húmedos (2014–2017). Probablemente son quemas en islas que la máscara de tierra y agua de FIRMS clasifica como agua.
  - **Nueva decisión:** descartar las fuentes fijas **por ubicación** (las celdas donde las detecciones se repiten año tras año, sean del tipo que sean) y **conservar los tipo 3 dispersos**. El criterio exacto para identificar una fuente fija (cuántas detecciones por celda, en cuántos años) se define al asignar los focos a la grilla (06/01).

## D-008
**Descartar detecciones de baja confianza** · 2026-11-19 · Vigente

- **Decisión:** eliminar los focos con `confidence = l` (baja).
- **Por qué:** suelen ser falsos positivos.
- **Nota:** en el archivo de S-NPP este filtro se aplicó durante la descarga (versión anterior del script). Desde [D-009](#d-009) se aplica en el notebook.

## D-009
**Los datos crudos no se modifican** · 2026-11-21 · Vigente

- **Decisión:** `data/raw/` guarda los datos tal como los entrega cada fuente. Toda limpieza se hace después y se guarda en `data/interim/`.
- **Por qué:** si una limpieza resulta equivocada, se puede rehacer sin volver a descargar. Es una práctica estándar de reproducibilidad.
- **Excepción conocida:** `focos_viirs_snpp.csv` ya tiene descartados los focos de baja confianza (ver [D-008](#d-008)). Para que quede 100 % crudo, se puede volver a descargar con `python src/ingesta/firms.py --forzar`.

## D-010
**Altura del río: 6 estaciones de Prefectura, 2 por zona** · 2026-11-26 · Vigente

- **Contexto:** la API del INA tiene 1.144 series de altura hidrométrica (variable 2) en todo el país; más de 90 están en la zona del Delta, de distintas fuentes (Prefectura, estaciones satelitales nuevas, puntos del Frente Delta).
- **Decisión:** usar las series de Prefectura Naval (`alturas_prefe`) de Diamante y Rosario (zona superior), San Nicolás y San Pedro (medio), Ibicuy y Zárate (inferior).
- **Por qué:** tienen registros diarios continuos desde antes de 2012 hasta hoy, y cubren las tres zonas donde se distribuyen los focos.
- **Alternativas descartadas:** estaciones satelitales `sat2` (empiezan en 2019–2020, no cubren la serie completa); puntos del Frente Delta (empiezan en 2025).
- **A tener en cuenta:** en el Delta inferior el nivel está influido por las mareas y las sudestadas del Río de la Plata, no solo por el caudal del Paraná.

## D-011
**Altura del río: promedio diario y comparación con la propia historia** · 2026-11-26 · Vigente

- **Contexto:** algunos años tienen varias mediciones por día (hasta 8, cada 3–6 horas) y otros una sola. Además, cada estación tiene su propio "cero" de escala y el río baja en pendiente hacia el mar, así que las alturas de distintas estaciones no son comparables entre sí.
- **Decisión:** (1) en el procesamiento, promediar las mediciones de cada día; (2) para el modelo, expresar la altura de cada estación respecto de su propio comportamiento normal (por ejemplo, diferencia con su promedio histórico del mismo mes), en lugar de usar los metros absolutos.
- **Por qué:** evita que los días con más mediciones pesen más, y permite comparar "qué tan bajo está el río" en todas las zonas con una misma escala.

## D-012
**Contar los focos de un solo satélite (S-NPP) para comparar años** · 2026-11-26 · Vigente

- **Contexto:** desde 2018 hay dos satélites con VIIRS (S-NPP y NOAA-20). Si se suman los focos de ambos, los años recientes parecen tener más focos solo porque hay más pasadas.
- **Decisión:** en las comparaciones entre años y en la correlación con el río se cuentan solo los focos de S-NPP, que cubre toda la serie desde 2012.
- **Por qué:** así todos los años se miden con la misma "vara". Con ambos satélites la correlación quedaba artificialmente más fuerte (−0,61 frente a −0,55 en el total).

## D-013
**Qué predice el modelo: al menos un foco en la semana siguiente** · 2026-12-03 · Vigente

- **Contexto:** sugerencia de Nanda (seguimiento de tesis) al revisar el Proyecto de Trabajo Final: precisar qué va a representar el mapa.
- **Decisión:** el primer modelo estima, para cada celda de 1 km, la probabilidad de detectar al menos un foco de calor durante la semana siguiente. La predicción se emite al cierre de cada semana y usa solo los datos disponibles en ese momento, considerando la demora con que se publica cada fuente.
- **Por qué:** define con precisión la variable objetivo y evita la fuga de información (usar, sin darse cuenta, datos que en la realidad todavía no se conocerían). Reemplaza la idea anterior de predecir a 7 y 14 días.
- **Pregunta central agregada:** cuánto mejora el pronóstico al sumar la altura del Paraná a la meteorología y al historial de focos. Se responde comparando modelos anidados (a: historial + estacionalidad; b: a + clima; c: b + río) sobre las mismas semanas.

## D-014
**Clima: ERA5-Land a través de Open-Meteo, un punto por zona (primera versión)** · 2026-12-03 · Vigente

- **Contexto:** la bajante no alcanza para explicar todos los años (2024–25 tuvo río bajo y pocos focos). Hace falta lluvia, temperatura, humedad y viento.
- **Decisión:** usar el reanálisis ERA5-Land (~11 km, desde 1950) mediante la API de Open-Meteo. Primera versión: series diarias en 3 puntos, uno por zona del Delta, ubicado en el centro de los focos de esa zona (promedio de latitud y longitud de los focos 2012–2026).
- **Por qué:** un reanálisis da datos en cualquier punto, incluso en las islas, donde no hay estaciones; la API no pide clave; ERA5-Land tiene mejor resolución que ERA5 (~25 km).
- **Alternativas:** estaciones del SMN (mediciones reales, pero pocas, ninguna en las islas y con serie histórica difícil de obtener). Quedan para **validar** ERA5-Land, por ejemplo contra Rosario Aero.
- **A tener en cuenta:** ERA5-Land se publica con unos 5 días de demora. Para respetar [D-013](#d-013), las variables de clima del modelo tienen que cortar al menos 5 días antes de la fecha de predicción.
- **Corrección (mismo día):** en Open-Meteo, ERA5-Land no trae lluvia, viento ni evapotranspiración (la primera descarga los dejó vacíos). Se piden los dos modelos a la vez: para cada variable se usa ERA5-Land si la tiene y, si no, ERA5 (~25 km). El script informa de qué modelo salió cada variable.
- **Experimento pendiente (Actividad 4):** comparar el modelo con clima hasta el día de la predicción frente a clima cortado 5 días antes. Si la diferencia es mínima, la demora no importa; si es grande, evaluar completar esos días (otra fuente, o pronósticos). Se descartó rellenar con estaciones del SMN porque el modelo recibiría al predecir un dato distinto del que usó para aprender.
- **Más adelante (Actividad 2):** pasar de 3 puntos a una grilla de puntos cada 0,1° sobre el área de estudio.

## D-015
**Usar solo períodos completos (meses o semanas)** · 2026-12-14 · Vigente

- **Contexto:** al revisar el notebook 02 se vio que incluye dos meses incompletos: enero de 2012 (los focos VIIRS empiezan el 20 de enero) y noviembre de 2026 (los datos llegan hasta la fecha de descarga). Esos meses tienen menos focos por tener menos días, no por haber menos quemas.
- **Decisión:** en el procesamiento final (Actividad 3) y en el modelo se usarán solo períodos completos: se descartan las semanas o meses del principio y del final de la serie que no tengan todos sus días con datos de todas las fuentes.
- **Por qué:** evita comparar períodos de distinta duración y que un período parcial parezca "tranquilo" cuando en realidad le faltan datos.
- **Estado actual:** el notebook 03 ya descarta el último mes incompleto. El notebook 02 no; el efecto es mínimo (2 de 179 meses, ninguno en temporada de quemas), así que sus resultados se mantienen.

## D-016
**Google Earth Engine: proyecto no comercial en el plan Comunidad** · 2026-12-14 · Vigente

- **Contexto:** Sentinel-2 y MapBiomas se procesarán en Google Earth Engine (GEE), que desde 2024 exige un proyecto de Google Cloud registrado.
- **Decisión:** proyecto de Google Cloud `tesis-quemas-delta`, creado con la cuenta de Google de la maestría, registrado para uso no comercial (investigación científica, regional) en el plan **Comunidad**: 150 horas de EECU (unidades de cómputo de Earth Engine) y **sin cuenta de facturación**. El ID del proyecto está en `config.yaml` → `gee`.
- **Por qué:** no requiere tarjeta ni facturación, y para una región acotada como el Delta, con resúmenes mensuales, el cómputo debería alcanzar.
- **Alternativa:** plan Colaborador (1.000 horas de EECU), que exige una cuenta de facturación activa aunque no cobra el uso no comercial. Se evaluará solo si el plan Comunidad no alcanza al procesar Sentinel-2.
- **A tener en cuenta:** la elegibilidad no comercial vence el 14/06/2028 (se renueva desde Earth Engine → Configuración → Administrar registro). Las credenciales de acceso quedan guardadas en la compu (`earthengine authenticate`), fuera del repositorio.

## D-017
**Fin de S-NPP: planificar la transición a NOAA-20** · 2026-12-18 · Provisoria

- **Contexto:** en los datos de S-NPP no hay focos después del 1/11/2026, mientras que NOAA-20 tiene focos todos los días de noviembre. La NOAA confirmó que la distribución de datos de S-NPP terminó en forma permanente el 2/11/2026 y recomienda pasar a NOAA-20 y NOAA-21. Los datos históricos de S-NPP siguen disponibles. También hubo huecos en NOAA-20 y NOAA-21 entre el 5 y el 7/11/2026.
- **Consecuencia:** la serie histórica (2012–2026) puede seguir usando S-NPP ([D-012](#d-012)), pero un modelo que se use hacia adelante (Actividad 6) va a recibir datos de NOAA-20 (y quizás NOAA-21).
- **A definir el 05/01:** cómo combinar los satélites en la base celda-semana. Opción a evaluar: usar el período en que funcionaron juntos S-NPP y NOAA-20 (2018–2026) para comparar cuántos focos detecta cada uno y empalmar las series. Responde también al pedido de Nanda (16/12).
- **Fuentes:** NOAA NESDIS, "Cessation of S-NPP data to users on November 02, 2026" (Update #4, 02/11/2026); NASA Earthdata, "Transitioning from Suomi NPP VIIRS & OMPS: What FIRMS Users Need to Know".
