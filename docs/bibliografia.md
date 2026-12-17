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
