# Bitácora de trabajo

Registro cronológico, la entrada más reciente arriba. Cada entrada: qué se hizo, resultados, decisiones (con enlace a [decisiones.md](decisiones.md)) y pendientes.

---

## 2026-12-23 · Balance de diciembre

**En mis palabras**
> En diciembre fui constante con la tesis: le dediqué parte de mi tiempo todos los días, y los días que no pude, igual busqué cumplir con todas las actividades planificadas en la semana. Además, logré definir un buen tema para la tesis junto con sus directores, según lo planificado. Estoy muy feliz y satisfecha.

**Qué se hizo**

| Área | Logros |
|---|---|
| Gestión | Plan de trabajo final entregado (4/12) y aprobado por Nanda (16/12). Dirección confirmada: Andrés Farall (director) y Fernanda Méndez (codirectora). |
| Datos | Clima diario 2012–2026 (ERA5-Land, D-014). Revisión de la limpieza de focos: tipo 3 por ubicación (D-007) y fin de S-NPP (D-017). Búsqueda de la capa oficial del Delta (D-006). |
| Análisis | Río frente a focos (notebook 02), clima frente a focos (notebook 03), hallazgo de las quemas de verano de 2023. |
| Satélites | Google Earth Engine configurado (D-016). Compuestos de Sentinel-2, NDVI y NBR (notebooks 04 y 06): 25 % del Delta con NBR muy bajo en agosto de 2020 frente a 5 % en 2024. |
| Bibliografía | Fichas de Caride (2022) y Santos (2025). Ideas de redacción para la introducción y el área de estudio. |
| Forma de trabajo | Desde el notebook 05 escribo yo el código, con la guía y la revisión del asistente. Declaré el uso de IA en el README. Sumé un repaso semanal los sábados. |

**Qué quedó pendiente**
- Meet con Andrés antes de su viaje (sin fecha confirmada).
- Respuesta del grupo de Kandus y del INA sobre la capa del Delta (pedida el 17/12).
- Consultar a Nanda sobre la política de la Austral sobre el uso de IA.

**Qué sigue en enero**
- Lecturas: Kandus (28/12), Schroeder et al. sobre VIIRS (29/12), Jain et al. (14/1), NBR y dNBR (21/1).
- La base celda-semana que pidió Nanda, para fines de enero: grilla de 1 km (4/1), combinación de S-NPP y NOAA-20 (5/1), cobertura satelital (11 al 15/1), focos y río por celda y semana, y medición del desbalance (18 al 22/1).
- Reunión con Nanda y Andrés cuando vuelvan de vacaciones.

---

## 2026-12-22 · NDVI y NBR con Sentinel-2 (notebook 06)

**Qué se hizo**
- Escribí el notebook `06_ndvi_nbr_gee.ipynb`, con la guía del asistente: compuestos mensuales de Sentinel-2 (mediana, menos de 60 % de nubes) de agosto de 2020 y agosto de 2024, cálculo del NDVI y del NBR, mapas y superficie con NBR muy bajo.
- Los dos compuestos tienen 38 imágenes cada uno (verificado: es una coincidencia).

**Resultados**
- **NDVI** (cuánta vegetación verde y sana hay), agosto de 2020: valores bajos en el Delta superior y medio, altos en el inferior. Los ríos se confunden con las zonas sin vegetación, porque el agua tiene NDVI negativo. Se ve un borde recto en diagonal, que es el límite entre pasadas del satélite (artefacto del compuesto, probablemente por el humo).
- **NBR** (si una zona se quemó): en 2020 se ven cicatrices de quema negras y bien definidas en el Delta superior y medio. Los ríos no se confunden con las quemas (salen con NBR alto). En 2024 casi no hay cicatrices.
- Superficie con NBR menor a −0,1 (posible área quemada): **3.674 km² en agosto de 2020 (25 % del área de estudio)** frente a **734 km² en agosto de 2024 (5 %)**. Coincide con lo encontrado en los focos (notebooks 02 y 03).
- **Límite:** un NBR bajo puede ser vegetación seca y no quemada (agosto es fin del invierno, con el río bajo). Para medir la superficie quemada hace falta el **dNBR** (NBR antes menos NBR después del fuego): lectura prevista para el 21/01.

---

## 2026-12-21 · Ficha de Santos (2025) y repaso semanal

**Qué se hizo**
- Se leyó Santos (2025), predicción de quemas en el Pantanal con aprendizaje automático (traducida del portugués con Google Traductor), y se agregó su ficha a `docs/bibliografia.md`.
- Aportes principales: es el antecedente metodológico más cercano (Random Forest, variables naturales y humanas, validación por año). Contradice a Caride (2022) sobre el ganado. Su muestreo balanceado (500 puntos quemados y 500 no quemados por año) puede explicar que todos sus modelos sobreestimaran las áreas quemadas: en la tesis, la evaluación se hará con la proporción real de celdas con focos.
- Se sumó a la guía, todos los sábados, el repaso de lo trabajado en la semana, con un cuestionario corto.

---

## 2026-12-18 · Revisión de las detecciones tipo 3 y de noviembre de 2026 (notebook 05)

**Qué se hizo**
- Creé el notebook `05_revision_tipo3_noviembre.ipynb`. Es el primero con el método nuevo: escribí yo el código, con la guía y la revisión del asistente.

**Detecciones tipo 3 ("costa afuera")**
- S-NPP tiene 114.043 detecciones tipo 0, 40.040 tipo 2 y 2.912 tipo 3 en el área descargada.
- La mayoría de los tipo 3 no están en el Río de la Plata sino en el Delta medio, cerca de San Nicolás (longitud mediana −60,15°).
- Casi la mitad (1.411) se amontona en un área de unos 2 km cerca de San Nicolás; hay amontonamientos menores en Villa Constitución (104) y Campana-Zárate (34): fuentes fijas.
- Las 1.097 restantes (38 %) están dispersas y siguen el patrón de las quemas: 558 en 2020, 213 en 2022, 109 en 2021 y casi ninguna en 2014–2017. Son probablemente quemas reales mal clasificadas.
- Decisión: descartar las fuentes fijas por ubicación y conservar los tipo 3 dispersos → [D-007](decisiones.md#d-007).

**Noviembre de 2026**
- S-NPP no tiene focos después del 1/11/2026; NOAA-20 tiene focos todos los días.
- La NOAA dio de baja S-NPP: sus datos dejaron de distribuirse el 2/11/2026, en forma permanente. Hay que planificar la transición a NOAA-20 → [D-017](decisiones.md#d-017).

---

## 2026-12-16 · Dirección definida y primera ficha bibliográfica

**Dirección**
- El mail del 4/12 con el TF salió sin el adjunto. Se reenvió el 16/12 a Nanda y Andrés con el PDF.
- Andrés propuso a Nanda (Fernanda Méndez) en la dirección. Quedó como codirectora en la carátula del TF (ella puede elegir si prefiere ser directora). Nanda lo revisa en enero.
- Andrés propuso un Meet antes de fin de año para dejar tareas para el verano. Falta la fecha.
- **Nanda aprobó el plan** (mail del 16/12): aceptó la codirección y dijo que ya se puede empezar a trabajar en el TF.

**Sugerencias de Nanda para el verano**
1. Armar una primera versión de la base por celda y semana con los focos VIIRS y la altura del río ya procesados.
2. Registrar cómo se combinan los datos de los dos satélites (S-NPP y NOAA-20). Ver [D-012](decisiones.md#d-012).
3. Registrar cómo se distinguen las semanas sin focos detectados de las semanas con poca cobertura satelital (por ejemplo, por nubosidad o por pasadas faltantes).
- Meet de los tres cuando Nanda vuelva de vacaciones (desde el 04/01/2027). Antes, si se puede, una primera reunión con Andrés.

**Bibliografía**
- Se leyó Caride (2022) y se creó `docs/bibliografia.md` con su ficha.
- Aportes principales: respalda el uso de variables antrópicas (ganado, población, viviendas rurales, caminos, calidad de vida) y advierte que los focos satelitales pueden incluir fuentes de calor industriales, lo que se va a revisar con las detecciones tipo 3.
- Diferencia central con la tesis: Caride busca explicar con una regresión por departamento; la tesis busca predecir por celda y por semana.

---

## 2026-12-15 · Primeros pasos con Google Earth Engine (notebook 04)

**Qué se hizo**
- Se creó y se corrió el notebook `04_practica_gee.ipynb`, de práctica: conexión al proyecto, carga del área de estudio, búsqueda de imágenes Sentinel-2, filtro por nubes, compuesto mensual y comparación de dos años.
- Superficie del área de estudio: 14.730 km² (la bibliografía habla de entre 14.000 y 17.500 km² para el Delta, según cómo se delimite).

**Resultados**
- En agosto de 2024 hay 81 imágenes Sentinel-2 sobre el área, tomadas en 12 días distintos (6 o 7 teselas por día). En cerca de la mitad de los días la nubosidad supera el 95 %. Con el filtro de menos de 20 % de nubes quedan 26 imágenes.
- La imagen con menos nubes (25/08/2024) cubre solo una esquina del área. Lección: "la imagen con menos nubes" no sirve como criterio para estudiar toda la región.
- El compuesto mensual (mediana de las imágenes con menos de 60 % de nubes) cubre todo el Delta y elimina las nubes. Por eso es el método que se va a usar para construir los índices.
- Comparación en falso color (B12, B8, B4) de agosto de 2020 y agosto de 2024: en 2020 se ven grandes superficies rojizas y marrones (áreas quemadas) en el Delta superior y medio, y una zona blanquecina que probablemente sea humo; en 2024 predomina el verde (vegetación sana). Esto coincide con lo encontrado en los notebooks 02 y 03: con el río igual de bajo, 2020 venía mucho más seco y tuvo muchísimas más quemas.
- La comparación es solo visual. Para medir la superficie quemada hace falta calcular el NBR y el dNBR (tarea del 22/12).

**Otros**
- Se agregó al `README.md` la sección "Uso de herramientas de inteligencia artificial" y se actualizó el estado de las fuentes y la lista de notebooks.
- A partir del notebook 05, escribo yo el código y el asistente lo revisa.

**Pendientes**
- [ ] Consultar con Nanda si la Universidad Austral tiene una política sobre el uso de IA en los trabajos finales.

---

## 2026-12-14 · Revisión del notebook 02

**Qué se hizo**
- Se volvió a correr el notebook 02 (ahora con `scipy`): correlación río–focos de −0,55 (todos los meses) y −0,61 (temporada); por zona en temporada, superior −0,57, medio −0,67, inferior −0,50.
- La tabla de alturas por estación ahora se muestra de norte a sur (antes salía en orden alfabético y no se veía cómo baja la altura media hacia el Río de la Plata).
- Se detectaron dos meses incompletos en el notebook 02 (enero de 2012 y noviembre de 2026) → [D-015](decisiones.md#d-015).

**Hallazgo: en 2023 las quemas fueron en verano, no en la temporada habitual**
- Los picos de 2023 fueron en enero (2.747 focos), febrero (1.987) y marzo (2.613): unos 7.350 focos entre enero y marzo, frente a solo 725 entre julio y septiembre.
- Por eso, en el análisis por temporada del notebook 03 (julio a septiembre), 2023 aparece como un año moderado cuando en realidad fue grave. Las quemas se adelantaron al verano, en coincidencia con una sequía fuerte y el río bajo.
- **A tener en cuenta:** la temporada de quemas más habitual es julio–septiembre, pero en años de sequía extrema puede haber quemas importantes en otros meses. Esto refuerza que el modelo prediga todas las semanas del año y no solo la temporada típica. Revisar en el procesamiento si conviene definir la "temporada" de forma flexible o analizar también el verano.
- Mencionar este punto en las observaciones de los notebooks 02 y 03.

**Google Earth Engine**
- Proyecto `tesis-quemas-delta` registrado para uso no comercial, plan Comunidad, sin facturación → [D-016](decisiones.md#d-016). Librería `earthengine-api` instalada y agregada a `requirements.txt`; autenticación hecha y prueba exitosa ("Earth Engine funciona").

**Pendientes**
- [x] Completar las observaciones del notebook 02.
- [x] Agregar la nota sobre 2023 en las observaciones del notebook 03.

---

## 2026-12-11 al 13 · Resultados del notebook 03 (clima vs. focos)

**Qué se hizo**
- Se instaló `scipy` (la necesita pandas para la correlación de Spearman; también explica por qué el notebook 02 no tenía resultados) y se agregó a `requirements.txt`.
- Se corrió el notebook 03 y se revisó paso por paso.

**Resultados (temporada jul–sep, S-NPP, 2012–2026)**
- 2020 y 2024 tuvieron el río igual de bajo (−1,0 m), pero en 2024 la lluvia de enero a junio superó el promedio (548 frente a 471 mm) y en 2020 estuvo por debajo (372 mm); la humedad mínima de 2024 (48,4 %) fue más cercana a lo normal (51,8 %) que la de 2020 (44,0 %). En julio–septiembre 2024 llovió incluso menos que en 2020: la diferencia está en la lluvia **previa** a la temporada.
- Relación dosis-respuesta: con río bajo y lluvia previa algo escasa en forma leve (2018, 2023) hay focos moderados; cuando ambas son fuertes (2020–2022), desastres. Con río alto pero sequía (2012–2013), unos 2.000 focos; con río alto y lluvia abundante (2014–2017), menos de 400.
- Correlaciones de Spearman en temporada: humedad mínima −0,66; anomalía del río −0,61; lluvia de los 3 meses previos −0,57; balance hídrico −0,49; lluvia del mes −0,40; temperatura máxima +0,31; viento +0,11.
- Conclusión: los incendios masivos ocurren cuando coinciden el río bajo y la falta de lluvia previa.

**Hipótesis alternativas a evaluar con el modelo**
- **Menos combustible:** después de las grandes quemas de 2020–2022, parte de la vegetación todavía se estaba recuperando en 2021 y 2023–2024 (2021 tuvo el río más bajo de la serie, −1,5 m, pero muchos menos focos que 2020). Se evaluará con el historial de quemas de cada celda.
- **Cambios en el comportamiento humano:** después de 2020 hubo más visibilidad pública, controles y causas judiciales. Es difícil de medir directamente; buscar proxies (por ejemplo, cambios normativos o de fiscalización por año).
- **Aporte propio del río:** como lluvia y río están relacionados, las correlaciones individuales no muestran si el río agrega información a la del clima. Se responde con modelos anidados (objetivo 4).

**Pendientes**
- [ ] Pegar las observaciones en el notebook 03, guardarlo con resultados y hacer commit.
- [ ] Volver a correr el notebook 02 (ahora con scipy) y guardarlo.

---

## 2026-12-09 · Notebook 03: clima vs. focos

**Qué se hizo**
- Se armó `notebooks/03_clima_vs_focos.ipynb` (adelanto de la tarea del 10/12) y se probó con los datos reales: clima mensual, anomalía del río, focos S-NPP, tabla por temporada (jul–sep), correlaciones de Spearman y gráfico río × lluvia previa. Explicación en `guia_codigo.md` (sección 7).
- Andrés Farall aceptó la dirección (mail del 3/12) y propuso como codirectora a Nanda o a Débora. El TF final se envió a ambos el 4/12.

**Pendientes**
- [ ] Correr el notebook 03 y escribir las observaciones.
- [ ] Correr el notebook 02 en la carpeta del proyecto (no tiene resultados guardados).
- [ ] Coordinar la primera reunión con Andrés.

---

## 2026-12-04 · Versión final del Proyecto de Trabajo Final

**Qué se hizo**
- Ajustes finales al TF: director Andrés Farall en la carátula; NDWI (agua superficial) y NDMI (humedad de la vegetación) diferenciados; fuente de clima actualizada (ERA5-Land y ERA5 vía Open-Meteo, SMN para validar); clima agregado a "Datos obtenidos" y al estado de avance (al 4/12); requerimiento de orientación experta adaptado a una dirección en modelado predictivo.
- Se corrigió una página en blanco antes de la Bibliografía (17 páginas).

**Pendientes**
- [ ] Entregar el TF a Nanda y compartirlo con Andrés.

---

## 2026-12-03 · Respuesta de Nanda y correcciones del Proyecto de Trabajo Final

**Qué se hizo**
- Nanda aprobó el tema y la estructura del proyecto. Pidió precisar el objetivo y la metodología.
- Nanda propuso como director interno a Andrés Farall (sede Pilar). Le escribí por WhatsApp y le compartí el proyecto.
- Correcciones en el Word: resumen, objetivos específicos (nuevo objetivo 4 sobre el aporte de la altura del río; ahora son 6), unidad de análisis y medición de los objetivos → [D-013](decisiones.md#d-013).
- Se registró en decisiones la [D-012](decisiones.md#d-012), que estaba mencionada pero faltaba.
- Se armó una guía diaria de tareas de diciembre a febrero (planilla externa).
- Datos climáticos: se eligió ERA5-Land vía Open-Meteo ([D-014](decisiones.md#d-014)) y se escribió `src/ingesta/clima.py` (sección `clima` en `config.yaml`). Documentado en `guia_codigo.md` (sección 6) y `datos.md`.

**Resultados del clima** (3 zonas, 2012-01-01 a 2026-11-26, sin datos faltantes)
- Primera descarga con lluvia, viento y evapotranspiración vacíos (ERA5-Land no los trae en Open-Meteo) → se agregó ERA5 como respaldo. Segunda descarga cortada por el límite de pedidos por minuto (HTTP 429) → el script ahora espera y reintenta.
- Lluvia anual (mm): 2020–2022 muy secos (496–682 mm en las tres zonas), 2023 todavía bajo (792–874), 2024–2025 cerca de lo normal (820–1.022). Primera pista para explicar por qué 2024–25 tuvo pocos focos con el río bajo: llovió bastante más.

**Pendientes**
- [ ] Entregar el TF corregido (viernes 04/12).
- [x] Correr `clima.py` y revisar el control de lluvia anual.
- [ ] Coordinar una charla con Andrés Farall; luego elegir con él y Nanda el codirector externo.

---

## 2026-12-01 · Preparación de la entrega del Proyecto de Trabajo Final

**Qué se hizo**
- Se actualizó el proyecto de tesis con la sección "6. Estudio de factibilidad y resultados preliminares" (datos obtenidos, limpieza, hallazgos, correlación río–focos y Figura 1); el plan de trabajo pasó a ser la sección 7.
- Se generó la versión en Word con el formato de la Universidad Austral (carátula con logo, Resumen, Índice, Times New Roman, subtítulos con ➢): `docs/entregas/MEDGC_Plan_TF_Luisina_Grippo.docx` (y su PDF).

**Pendientes**
- [ ] Revisar el Word completo.
- [ ] Decidir si el repositorio de GitHub pasa a público antes de entregar (o quitar el enlace).
- [ ] Entregar a la encargada de seguimiento (objetivo: viernes 04/12).

---

## 2026-11-26 (madrugada) · Notebook 02: río vs. focos

**Qué se hizo**
- Se creó `notebooks/02_rio_vs_focos.ipynb`: altura diaria, anomalía mensual del río, focos por mes, gráfico conjunto y correlación de Spearman (total y por zona).
- Se probó con los datos reales antes de pasarlo (todavía no lo corrí).
- Se decidió contar focos de un solo satélite para comparar años ([D-012](decisiones.md#d-012)).

**Resultados preliminares (S-NPP, 179 meses, 2012-01 a 2026-11)**

| Período | Correlación de Spearman (anomalía del río vs. focos) |
|---|---|
| Todos los meses | **−0,55** |
| Temporada (julio–septiembre) | **−0,61** |

| Zona | Todos los meses | Temporada |
|---|---|---|
| Superior | −0,45 | −0,57 |
| Medio | −0,58 | **−0,67** |
| Inferior | −0,54 | −0,50 |

**Hallazgos**
- Relación inversa moderada a fuerte: cuando el río está más bajo de lo normal, hay más focos. Es más fuerte en temporada y en el Delta medio.
- Entre 2020 y 2023 el río estuvo hasta 1,8 m por debajo de lo normal, y ahí están los grandes picos de focos.
- **Matiz importante:** en 2024–2025 el río también estuvo bajo de lo normal, pero hubo pocos focos. La bajante favorece las quemas pero no alcanza sola: hay otros factores (lluvias, vegetación ya quemada, controles posteriores a 2020–2022, decisiones humanas). Es un punto para investigar y un argumento a favor de un modelo con varias variables.

**Pendientes**
- [ ] Correr el notebook 02 y completar sus observaciones.
- [ ] Investigar por qué 2024–2025 tuvieron pocos focos con el río bajo.

---

## 2026-11-26 · Lectura de los gráficos, distribución por zonas y altura del río

**Qué se hizo**
- Se interpretaron los gráficos del notebook `01_eda_focos` (ejercicio de observaciones).
- Se generó `reports/figures/eda_focos_mapa_referencias.png`: el mapa de densidad con ciudades, norte y tres zonas aproximadas por latitud (superior: norte de −33,0°; medio: −33,0° a −33,6°; inferior: sur de −33,6°).

**Resultados: porcentaje de focos por zona (2012–2026, ambos satélites)**

| Zona | Referencia | % de focos |
|---|---|---|
| Superior | Diamante – Rosario/Victoria | 23 % |
| Medio | Rosario – San Pedro | 40 % |
| Inferior | San Pedro – Tigre | 37 % |

| Año | Superior | Medio | Inferior |
|---|---|---|---|
| 2014 | 12 % | 17 % | 71 % |
| 2018 | 59 % | 22 % | 20 % |
| 2020 | 37 % | 50 % | 13 % |
| 2021 | 8 % | 35 % | 56 % |
| 2022 | 13 % | 48 % | 39 % |
| 2023 | 2 % | 16 % | 82 % |
| 2025 | 46 % | 20 % | 35 % |

**Hallazgos**
1. **Estacionalidad:** agosto es el mes con más focos casi todos los años (temporada julio–septiembre).
2. **Años extremos:** 2020 y 2022 concentran la mayor cantidad de focos; en 2023 hubo un pico atípico en enero–marzo. Coinciden con la bajante del Paraná y la sequía.
3. **La zona más afectada cambia según el año:** el riesgo no está fijo en un lugar. El modelo debe trabajar por celda/zona, no con el Delta como un todo.

**Nota:** las zonas son bandas de latitud aproximadas y tienen distinta superficie; los porcentajes no están normalizados por área.

**Altura del río (misma sesión)**
- Se descargó el listado de series del INA (`data/raw/rio/series_ina.geojson`, 1.144 series de altura) y se eligieron 6 estaciones de Prefectura ([D-010](decisiones.md#d-010)).
- Se creó y corrió `src/ingesta/rio.py`: 41.051 registros de 6 estaciones, 2012–2026.

**Altura media anual del río (m), promediando primero por día**

| Año | Diamante | Rosario | San Nicolás | San Pedro | Ibicuy | Zárate |
|---|---|---|---|---|---|---|
| 2014 | 3,98 | 3,65 | 2,86 | 2,08 | 1,05 | 0,89 |
| 2016 | 4,69 | 4,17 | 3,44 | 2,82 | 1,69 | 1,26 |
| 2019 | 3,54 | 3,14 | 2,56 | 1,88 | 1,02 | 0,98 |
| **2020** | **1,45** | **1,16** | **1,02** | **0,69** | **0,17** | **0,62** |
| **2021** | **1,19** | **0,90** | **0,80** | **0,57** | **0,06** | **0,55** |
| **2022** | **1,67** | **1,28** | **1,01** | **0,74** | **0,16** | **0,60** |
| 2023 | 2,96 | 2,48 | 1,92 | 1,29 | 0,63 | 0,78 |
| 2025 | 2,07 | 1,72 | 1,15 | 0,92 | 0,25 | 0,73 |

**Hallazgos**
- En 2020–2022 el río estuvo entre 2 y 3 metros por debajo de los años normales en Rosario y Diamante: son exactamente los años con más focos. Primera evidencia directa a favor de la hipótesis de la tesis.
- 2016 fue el año más alto del período (crecida) y uno de los de menos focos (328).
- El mínimo en Rosario fue −0,43 m (12/01/2022), en coincidencia con un pico de focos en enero de 2022.
- En el Delta inferior (Zárate) la variación entre años es mucho menor: el nivel está amortiguado por el Río de la Plata.
- Algunos años tienen más de un registro por día (p. ej. 2016–2017, cada 6 horas): hay que promediar por día antes de analizar ([D-011](decisiones.md#d-011)).

---

## 2026-11-23 · Documentación del proyecto

**Qué se hizo**
- Se creó la carpeta `docs/` con bitácora, diccionario de datos, registro de decisiones y guía del código.
- Se descargaron los focos de NOAA-20 (130.507 en el rectángulo de descarga).
- Se corrió el notebook `01_eda_focos` completo con los dos satélites.

**Resultados (S-NPP + NOAA-20)**

| Paso | Focos |
|---|---|
| Descargados (ambos satélites) | 289.118 |
| Descartados por baja confianza | 9.949 (todos de NOAA-20; S-NPP ya venía filtrado) |
| Descartados por fuente fija / costa afuera | 66.313 |
| Quedan | 212.856 |
| **Dentro del área de estudio** | **170.196** (80,0 %) |

| Año | S-NPP | NOAA-20 | Total |
|---|---|---|---|
| 2012–2017 | 328 a 3.100 por año | — | — |
| 2018 | 3.800 | 2.916 | 6.716 |
| 2019 | 960 | 995 | 1.955 |
| 2020 | 32.606 | 30.207 | 62.813 |
| 2021 | 11.943 | 11.064 | 23.007 |
| 2022 | 19.654 | 21.004 | 40.658 |
| 2023 | 8.720 | 8.734 | 17.454 |
| 2024 | 982 | 931 | 1.913 |
| 2025 | 1.589 | 1.685 | 3.274 |
| 2026 | 2.241 | 2.182 | 4.423 |

**Hallazgos**
- Los dos satélites registran cantidades muy parecidas año a año y mes a mes: es una validación cruzada de que los datos son consistentes.
- NOAA-20 tiene datos en el área desde mediados de 2018.
- En agosto de 2022, donde S-NPP tenía un hueco, NOAA-20 registra más focos (~7.600 vs. ~6.400 en el mes): confirma que suma información donde S-NPP falla.

**Pendientes**
- [ ] Completar la sección "Observaciones" del notebook con las conclusiones propias.

---

## 2026-11-21 · Recorte al Delta, limpieza y segundo satélite

**Qué se hizo**
- Se inicializó Git y se subió el proyecto a GitHub (`lgrippo/tesis-quemas-delta`).
- Se renombró `focos_viirs_delta.csv` → `focos_viirs_snpp.csv` (un archivo por satélite).
- Se reescribió `src/ingesta/firms.py` para descargar varios satélites (S-NPP y NOAA-20) sin repetir los ya descargados.
- Se creó el polígono provisorio del área de estudio: `data/raw/limites/area_estudio_provisoria.geojson` → [D-006](decisiones.md#d-006).
- Se creó el notebook `notebooks/01_eda_focos.ipynb` (limpieza, recorte, gráficos). Se probó con los datos de S-NPP.
- Se agregó `geopandas` a `requirements.txt` y se ajustó `.gitignore` para versionar el polígono.

**Resultados (solo S-NPP, 2012-01-20 a 2026-11-19)**

| Paso | Focos |
|---|---|
| Descargados en el rectángulo de descarga | 158.611 |
| Descartados por baja confianza | 0 (el archivo ya venía filtrado, ver [datos.md](datos.md)) |
| Descartados por fuente fija / costa afuera (tipo 2 y 3) | 42.952 |
| Quedan | 115.659 |
| **Dentro del área de estudio** | **90.478** (78,2 %) |

| Año | Focos en el Delta | Año | Focos en el Delta |
|---|---|---|---|
| 2012 | 3.100 | 2020 | **32.606** |
| 2013 | 2.914 | 2021 | 11.943 |
| 2014 | 360 | 2022 | **19.654** |
| 2015 | 916 | 2023 | 8.720 |
| 2016 | 328 | 2024 | 982 |
| 2017 | 365 | 2025 | 1.589 |
| 2018 | 3.800 | 2026 | 2.241 |
| 2019 | 960 | | |

**Hallazgos**
- Los años de bajante del Paraná y sequía (2020–2023) concentran la gran mayoría de los focos. En 2020 hubo unas 100 veces más focos que en 2016.
- La temporada principal es julio–septiembre, con pico en agosto. En 2023 hubo un pico atípico en enero–marzo, fuera de temporada.
- Las detecciones tipo 2 ("fuente fija") se concentran en solo 19 celdas de ~1 km, con 2.000–3.000 detecciones por año, constantes con o sin sequía: son fuentes industriales (probablemente plantas de la ribera como San Nicolás, Villa Constitución, Zárate-Campana). Sin filtrarlas, los años tranquilos aparecían inflados (2014: 3.669 → 360) → [D-007](decisiones.md#d-007).
- Hay huecos sin datos de S-NPP en plena temporada (p. ej. 31/07–09/08/2022) que parecen interrupciones del satélite → motivo para sumar NOAA-20 → [D-005](decisiones.md#d-005).

**Pendientes que surgieron**
- [ ] Reemplazar el polígono provisorio por una capa oficial (ecorregión o área PIECAS-DP). Consultar con el director.
- [x] Revisar dónde caen las 2.547 detecciones tipo 3 ("costa afuera") dentro del Delta. → 18/12, notebook 05.
- [x] Verificar los 0 focos del 4 al 19/11/2026 (¿interrupción del satélite o demora en la publicación?). → 18/12: fin de S-NPP (D-017).

---

## 2026-11-19 · Primera descarga de focos (S-NPP)

**Qué se hizo**
- Se armó la estructura del proyecto en `~/Documents/tesis-quemas-delta`.
- Se descargaron los focos VIIRS S-NPP de 2012 a 2026 con la API de FIRMS.
- Primer intento falló con error HTTP 400: la API acepta bloques de 1 a 5 días, no 10 → [D-003](decisiones.md#d-003).

**Resultados**
- 158.611 focos en el rectángulo de descarga (incluye campos y ciudades fuera del Delta).
- Criterio de factibilidad cumplido: hay datos suficientes para modelar.

---

## 2026-11-17 y 18 · Definición del tema y plan de tesis

**Qué se hizo**
- Cambio de tema de tesis: de detección de tendencias en productos tecnológicos a predicción del riesgo de quemas en el Delta del Paraná.
- Redacción del proyecto de tesis (documento externo, ver [README](README.md)).
- Revisión de antecedentes: no se encontró un modelo predictivo de quemas para el Delta; el sistema nacional de peligro de incendios no tiene componente de predicción de ocurrencia basado en variables humanas (Caride, 2022).
- Se incorporó el componente humano como factor central del modelo → [D-002](decisiones.md#d-002).
- Se armó la lista de posibles directores (documento externo).
