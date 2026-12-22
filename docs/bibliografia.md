# Fichas bibliográficas

Una ficha por lectura, con lo que hizo cada trabajo y lo que aporta a la tesis. La más reciente va al final.

---

## Caride (2022)

**Referencia:** Caride, V. (2022). Modelando el riesgo de incendios en Argentina: una contribución a las políticas de manejo del fuego. *Revista de Investigación en Modelos Financieros*, 11(2), 17–33. https://doi.org/10.56503/rimf/Vol.2(2022)p.17-33 (versión actualizada el 27/11/2024).

**Qué pregunta responde**

¿Qué factores humanos explican que en algunos departamentos de la Argentina haya más incendios que en otros? El trabajo estudia dónde se **inician** los incendios (la ocurrencia), no cómo se propagan. Su objetivo es aportar información para las políticas públicas de manejo del fuego.

El punto de partida es que el sistema argentino de peligro de incendios se basa en el sistema canadiense, que tiene tres componentes: un índice meteorológico (FWI), una predicción de ocurrencia (FOP) y un modelo de comportamiento del fuego (FBP). Argentina solo calcula el FWI. Como la mayoría de los incendios tienen causas humanas, falta el componente que predice la ocurrencia a partir de esas causas. Este trabajo es un primer paso hacia ese componente.

**Qué datos usó**

- **Unidad de análisis:** el departamento. **Período:** 2015–2019, todo el país.
- **Variable a explicar:** la cantidad de incendios por superficie, según dos fuentes: los incendios declarados por las provincias y los focos de calor del satélite VIIRS (NASA), la misma fuente que uso en mi tesis.
- **Variables explicativas,** en cinco grupos:
  - **Actividad agropecuaria:** stock bovino (SENASA), cultivos y maquinaria (Censo Nacional Agropecuario 2018) y precios internacionales de carne y granos.
  - **Acceso e infraestructura:** kilómetros de rutas y de tendido eléctrico, viviendas rurales y población, todo por superficie.
  - **Calidad de vida:** empleo agrario, ocupados permanentes e Índice de Calidad de Vida.
  - **Turismo rural.**
  - **Meteorología:** un componente del índice FWI (el FFMC), del Servicio Meteorológico Nacional.
- Muchas variables vienen de censos, así que tienen un solo valor para todo el período.

**Qué método usó**

Usó una regresión lineal estimada por Mínimos Cuadrados Ordinarios (MCO), un modelo econométrico elegido porque es fácil de interpretar. Probó tres versiones (lineal, semilogarítmica y logarítmica en ambos lados) y eligió la logarítmica (Log-Log). En ese modelo, cada coeficiente indica en qué porcentaje cambian los incendios cuando una variable aumenta un 1 %.

Para llegar al modelo final, eliminó las variables muy correlacionadas entre sí y después las que no resultaron significativas o tenían un signo contrario al esperado. Corrigió la heterocedasticidad (que la variabilidad del error no sea pareja entre departamentos). Intentó usar datos de panel (seguir a cada departamento año a año), pero lo descartó por falta de datos completos. No analizó la autocorrelación espacial y lo deja para trabajos futuros.

**Qué encontró**

El modelo final explica alrededor del 43 % de las diferencias en incendios entre departamentos (R² = 0,43).

- **Aumentan los incendios:** más ganado, más población, más viviendas rurales, más caminos y condiciones meteorológicas más secas. Por ejemplo, un 1 % más de stock ganadero se asocia con alrededor de un 0,15 % más de incendios.
- **Disminuyen los incendios:** mejor calidad de vida y más empleo.

A partir de esto, el autor recomienda mejorar las condiciones de vida de la población rural, capacitar a los productores ganaderos en el uso del fuego, vigilar las zonas cercanas a caminos y concientizar a la población de las áreas urbanas que lindan con zonas rurales.

**Qué me sirve para mi tesis**

- Es un antecedente argentino que muestra que las variables humanas explican la ocurrencia de incendios. Respalda la inclusión de variables antrópicas en mi modelo.
- Me da una lista de variables candidatas y sus fuentes: stock bovino (SENASA), viviendas rurales y cultivos (Censo Nacional Agropecuario 2018), caminos (IGN) y población.
- Sostiene que el sistema nacional no predice la ocurrencia de incendios. Ese es el vacío que mi trabajo aborda para el Delta.
- Advierte que los focos de calor satelitales pueden incluir fuentes de calor industriales y sobreestimar los incendios. Lo tengo en cuenta en la limpieza de los focos (detecciones tipo 3).

**Qué diferencias tiene con mi trabajo**

| | Caride (2022) | Mi tesis |
|---|---|---|
| Objetivo | **Explicar** qué factores influyen y cuánto | **Predecir** dónde y cuándo habrá focos |
| Método | Regresión lineal (econometría) | Aprendizaje automático, comparado con modelos más simples |
| Área | Todo el país | Delta del Paraná |
| Unidad de análisis | Departamento | Celda de 1 km |
| Escala temporal | Período 2015–2019 agrupado | Semana, 2012 en adelante |
| Variables | Principalmente antrópicas, con una sola meteorológica | Antrópicas, meteorológicas e hidrológicas (altura del río) |
| Vecindad | No considera la influencia de los departamentos vecinos | Incluye el historial de quemas de las celdas vecinas |

**Dudas o cosas que no entendí**

- Resueltas: qué significa "econométrico" (se refiere al método, la regresión, no a variables económicas) y cómo se interpreta un modelo Log-Log (cada coeficiente es un porcentaje).

## Santos (2025)

**Referencia:** Santos, F. M. F. dos (2025). *Fatores naturais e antrópicos na ocorrência de queimadas no Pantanal: uma abordagem preditiva.* Dissertação (Mestrado em Geografia), Universidade Federal de Uberlândia. https://doi.org/10.14393/ufu.di.2025.5543

**Qué pregunta responde**

¿Es posible predecir dónde habrá quemas en el Pantanal usando 30 años de datos? Además, busca determinar qué variables naturales y humanas son importantes para la predicción y mapear las zonas donde las quemas fueron más frecuentes entre 1993 y 2022.

**Qué datos usó**

| Tipo | Variable | Fuente |
|---|---|---|
| Quemas (lo que predice) | Área quemada por año, 1993–2022 | MapBiomas, a partir de imágenes Landsat de 30 m |
| Clima | Lluvia anual, temperatura, humedad del suelo | CHIRPS (lluvia) y ERA5-Land (la misma fuente de clima que uso yo) |
| Vegetación | Humedad de la vegetación (índice de Gao, 1996) | Landsat 5, 7 y 8 |
| Suelo y vegetación | Tipo de suelo y de vegetación | IBGE |
| Humanas | Distancia a ciudades, rutas, edificaciones y ríos; densidad de ganado bovino por municipio | IBGE, OpenStreetMap, Google Open Buildings, ANA |

- Área de estudio: el Pantanal brasileño, unos 138.000 km² (casi 10 veces el Delta). Todas las variables se llevaron a píxeles de 30 m y a valores anuales.
- **Ojo con el nombre del índice:** lo llama NDWI, pero usa la versión de Gao (1996), que mide el agua de la vegetación. Es lo que en mi tesis llamo **NDMI** (humedad: si las plantas están secas o hidratadas). El **NDWI** que uso yo es el de McFeeters, que mide si hay agua en superficie.

**Qué método usó**

1. **Muestreo balanceado:** cada año tomó 500 puntos quemados y 500 no quemados, para que el modelo aprenda bien las dos clases.
2. **Selección de variables:** eliminó las que casi no variaban, las muy correlacionadas entre sí (correlación de Spearman mayor a 0,95) y las que el modelo casi no usaba.
3. **Tres modelos:** Random Forest, KKNN (clasifica un punto mirando a sus "vecinos" más parecidos) y una red neuronal (avNNet).
4. **Validación por año:** entrenó con todos los años menos uno y probó con el año que dejó afuera, repitiéndolo para cada año (29 años; descartó 1999 por errores en los datos).
5. **Métricas:** exactitud, Kappa (cuánto acierta el modelo más allá del azar), F1, sensibilidad (cuántas quemas detecta) y especificidad (cuántas veces acierta cuando dice "no hay quema").

**Qué encontró**

| Modelo | Exactitud | F1 | Kappa | Sensibilidad | Especificidad |
|---|---|---|---|---|---|
| Random Forest | 0,68 | 0,71 | 0,37 | 0,80 | 0,57 |
| KKNN | 0,67 | 0,68 | 0,35 | 0,70 | 0,65 |
| Red neuronal | 0,67 | 0,67 | 0,34 | 0,69 | 0,64 |

- Random Forest fue el mejor modelo: detecta el 80 % de las quemas (buena sensibilidad), pero da bastantes falsas alarmas (especificidad de 0,57).
- **Todos los modelos sobreestimaron las áreas quemadas,** y concentraron las predicciones en el sur del Pantanal, donde históricamente hay más quemas.
- **No pudieron predecir 2020:** ese año las quemas se dieron en zonas donde casi nunca hay fuego.
- Variables más importantes en Random Forest: humedad de la vegetación, distancia a ciudades, lluvia, distancia a rutas y temperatura.
  - Vegetación seca → más quemas.
  - Rutas: la mayoría de las quemas ocurren a menos de 5 km de una ruta.
  - Lluvia: sorprendentemente, más quemas con lluvias altas (1.000–1.500 mm por año). La autora lo explica porque más lluvia hace crecer más pasto, que después se seca y es combustible.
  - Ganado: menos ganado → más quemas. Lo explica con el "boi bombeiro" (buey bombero): el ganado come el pasto y reduce el combustible.

**Qué me sirve para mi tesis**

- Es un antecedente metodológico de lo que venimos trabajando: predicción con aprendizaje automático en un gran humedal sudamericano, con variables naturales y humanas, y validación por año, como la validación temporal que propongo.
- Muestra una contradicción con Caride (2022) sobre el ganado (más ganado → más incendios en Caride; menos ganado → más quemas en Santos). Sirve para ser críticos y examinar otras alternativas, y para preguntarse qué pasa en el Delta.
- Hay que tener presente que sus resultados pueden variar respecto de los míos, porque trabaja con otra ventana de tiempo (años, no semanas).
- El error en la predicción de 2020 es una advertencia: un modelo que aprende que las quemas ocurren "donde siempre" puede no anticipar un año anómalo.

**Qué diferencias tiene con mi trabajo**

| | Santos (2025) | Mi tesis |
|---|---|---|
| Lugar | Pantanal brasileño (~138.000 km²) | Delta del Paraná (~14.700 km²) |
| Qué se predice | Área quemada (MapBiomas, Landsat) | Focos de calor (VIIRS) |
| Escala temporal | Año | Semana |
| Unidad espacial | Píxel de 30 m | Celda de 1 km |
| Clases | Balanceadas en entrenamiento y evaluación (500/500) | Evaluación con la proporción real de celdas con focos |
| Agua | Distancia a los ríos | Altura del río Paraná |
| Zonas de inundación | Describe las subregiones, pero no las usa como variable | Idea a evaluar: unidades de paisaje de Malvárez (1999) |

- El muestreo balanceado puede explicar la sobreestimación de las áreas quemadas: el modelo aprende que las quemas son tan frecuentes como las no quemas. En mi trabajo, la evaluación se va a hacer con la proporción real y, si se balancea el entrenamiento, hay que corregir (calibrar) las probabilidades.
- El ganado: Santos usa la densidad bovina por municipio; en mi tesis, la ganadería es una de las variables antrópicas a incorporar (SENASA).

**Dudas o cosas que no entendí**

- Resuelta: qué es el muestreo balanceado y por qué puede inflar las predicciones.
- Para conversar con Andrés: cómo tratar el desbalance de clases en el entrenamiento (submuestreo o pesos de clase) y cómo calibrar las probabilidades.

---

---

## Para leer o citar más adelante

- **Kandus, P. y Quintana, R. D. (2018).** The Paraná River Delta. En *The Wetland Book* (pp. 813–821). Springer. https://doi.org/10.1007/978-94-007-4001-3_232. Define la región del Delta como un mosaico de humedales de más de 17.500 km² en los últimos 330 km del Bajo Paraná. Útil como cita en inglés para la introducción.
- **Malvárez, A. I. (1999).** Delimitación de la Región del Delta del Paraná y sus unidades de paisaje. Referencia del área de estudio (D-006). Completar la referencia exacta con la lectura de Kandus (28/12).
- **Benzaquén, L. et al. (eds.) (2017).** *Regiones de humedales de la Argentina*. Ministerio de Ambiente y Desarrollo Sustentable.
- **Kandus, P., Morandeira, N. y Schivo, F. (eds.) (2010).** *Bienes y servicios ecosistémicos de los humedales del Delta del Paraná*. Fundación Humedales / Wetlands International.
- **Castro Sardiña, L. S., García, P. E. y Menéndez, Á. N. (2018).** Elaboración de un SIG para el análisis de propuestas estratégicas en el Delta del Paraná, Argentina. IFRH 2018, INA.

**Idea de variable:** la unidad de paisaje de cada celda (Malvárez, 1999). Cada unidad se inunda distinto, así que los factores (río, lluvia, actividad humana) pueden influir de forma diferente en cada una. Requiere conseguir la capa (pedida el 17/12).
