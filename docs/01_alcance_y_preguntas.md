# Alcance y preguntas de análisis

## 1. Problema de negocio

Una jefatura de ingeniería clínica necesita identificar señales de
tecnovigilancia externas que orienten la revisión de mantenimiento preventivo y
la evaluación de riesgos durante la compra de equipos. No se pretende decidir
sobre atención clínica ni estimar una tasa real de falla.

## 2. Audiencia y producto final

- **Audiencia:** jefatura de ingeniería clínica hospitalaria.
- **Producto:** notebook reproducible, tablas agregadas para Tableau Public,
  dashboard y presentación ejecutiva de 5 a 10 minutos.
- **Ámbito geográfico:** datos regulatorios de Estados Unidos; se interpretan
  como referencia, no como evidencia directa del parque tecnológico argentino.

## 3. Alcance inicial (a validar en la etapa de prueba)

| Decisión | Definición inicial | Por qué |
|---|---|---|
| Período | 2018-01-01 a 2025-12-31 | Permite comparar años completos y limita el volumen. |
| Categorías | FRN: bombas de infusión; CBK: ventiladores continuos de uso institucional; MKJ: desfibriladores externos automáticos no vestibles; MHX: monitores fisiológicos con alarmas | Se eligió un código FDA específico y comparable por categoría. |
| Unidad de recalls | Registro de recall por `product_code` | El código FDA identifica una categoría regulatoria; no es un modelo individual. |
| Unidad de eventos | Reporte adverso que contiene un dispositivo del `product_code` seleccionado | Un reporte puede incluir varios dispositivos; se conservará esa condición. |
| Resultado | Volúmenes, distribuciones y patrones descriptivos | No se calcularán tasas de falla ni causalidad. |

Los códigos se confirmaron con la clasificación oficial de la FDA y una prueba
de volumen de la API el 2026-12-12. El detalle y las fuentes están en
`docs/04_seleccion_codigos.md`.

## 4. Pregunta central

**¿Cómo se distribuyen los recalls y los reportes de eventos adversos graves en
cuatro categorías de equipos hospitalarios entre 2018 y 2025, qué problemas se
reportan con mayor frecuencia y qué señales pueden orientar la tecnovigilancia
hospitalaria?**

## 5. Preguntas específicas, ordenadas por importancia

### P1 — Evolución de recalls

¿Cómo evolucionan anualmente los recalls por categoría de equipo?

- **Métrica:** cantidad de recalls únicos por año y categoría.
- **Visual sugerida:** línea anual por categoría.

### P2 — Duración de la resolución

¿Cuál es la mediana de días entre el inicio y el cierre de un recall, y cómo
cambia según categoría?

- **Métrica:** mediana y distribución de `fecha_cierre - fecha_inicio`.
- **Regla de calidad:** excluir y cuantificar fechas faltantes, negativas o no
  interpretables; un recall abierto no se tratará como cerrado.

### P3 — Causas de recalls y señal de problemas en eventos

¿Qué causas raíz de recalls aparecen con más frecuencia en cada categoría y
qué proporción de sus eventos indica un problema de producto?

- **Métrica:** frecuencia de causas raíz y proporción de eventos con
  `product_problem_flag`.
- **Visual sugerida:** barras horizontales por categoría.
- **Tratamiento:** se documentará toda agrupación manual del motivo textual
  del recall. No se inferirán problemas específicos desde texto de eventos.

### P4 — Perfil de severidad de eventos reportados

¿Qué proporción de los reportes corresponde a muerte, lesión y
malfuncionamiento en cada categoría?

- **Métrica:** conteos y porcentajes dentro de cada categoría.
- **Visual sugerida:** barras apiladas al 100 % y total de reportes visible.

### P5 — Señal exploratoria entre ambas fuentes

¿Qué categorías concentran simultáneamente más recalls y más eventos graves
reportados?

- **Métrica:** recalls únicos y eventos graves por categoría y año.
- **Interpretación permitida:** priorización exploratoria de revisión.
- **Interpretación prohibida:** afirmar que una categoría tiene mayor riesgo
  real o que los eventos fueron causados por los recalls.

## 6. KPIs que sí se informarán

1. Recalls por categoría y año.
2. Mediana de días de cierre de recalls, con cantidad de registros válidos.
3. Porcentaje y cantidad de eventos graves reportados por categoría.
4. Participación de los tres problemas/categorías de causa más frecuentes.

El cruce de eventos graves y recalls será un análisis complementario, no un KPI
de riesgo.

## 7. Criterios de éxito

- Todas las figuras responden una pregunta definida en este documento.
- Cada hallazgo sigue: **dato → interpretación → recomendación prudente**.
- Los datos crudos son reproducibles y se preservan sin modificaciones.
- Se documentan filtros, exclusiones, campos usados y fecha de extracción.
- Se declaran límites: ausencia de denominador, sesgo de notificación,
  imposibilidad de inferir causalidad y contexto estadounidense.

## 8. Decisiones pendientes, antes de analizar

1. Confirmar códigos FDA para cada categoría con la fuente oficial.
2. Confirmar los nombres reales de campos y su cobertura mediante una prueba.
3. Estimar el tamaño de descarga para definir si se trabaja por API o archivos
   oficiales descargables.
4. Definir la versión final de las categorías a partir de volumen, relevancia y
   calidad de los registros.
