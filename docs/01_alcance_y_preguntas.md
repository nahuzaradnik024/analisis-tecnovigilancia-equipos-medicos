# Alcance y preguntas de análisis

## Problema que quiero resolver

En este proyecto busco identificar señales externas de tecnovigilancia que me ayuden a priorizar la revisión de mantenimiento preventivo y la evaluación técnica de equipos médicos durante una compra. No busco tomar decisiones clínicas ni calcular una tasa real de falla.

## Para quién y qué voy a entregar

- **Audiencia:** una jefatura de ingeniería clínica hospitalaria.
- **Producto final:** un notebook reproducible, tablas agregadas para Tableau Public, un dashboard y una presentación ejecutiva de 5 a 10 minutos.
- **Contexto de los datos:** uso registros regulatorios de Estados Unidos como referencia técnica; no los tomo como una descripción directa del parque tecnológico argentino.

## Alcance definido

| Decisión | Definición | Criterio |
|---|---|---|
| Período | Del 2018-01-01 al 2025-12-31 | Comparo ocho años completos y mantengo un volumen manejable. |
| Categorías | FRN: bombas de infusión; CBK: ventiladores continuos de uso institucional; MKJ: desfibriladores externos automáticos no vestibles; MHX: monitores fisiológicos con alarmas | Uso un código FDA específico y comparable por categoría. |
| Unidad de recalls | Número de retiro/corrección de producto (`product_res_number`) | Distingo 560 registros de producto de 294 eventos regulatorios. El código FDA identifica la categoría. |
| Unidad de eventos | Reporte adverso que incluye un dispositivo del `product_code` seleccionado | Un reporte puede incluir más de un dispositivo; voy a conservar esa condición al interpretar resultados. |
| Resultado | Volúmenes, distribuciones y patrones descriptivos | No voy a calcular tasas de falla ni afirmar causalidad. |

Confirmé los códigos con la clasificación oficial de la FDA y una prueba de volumen de la API el 2026-12-12. Dejo el detalle y las fuentes en [docs/04_seleccion_codigos.md](04_seleccion_codigos.md).

## Pregunta central

**¿Cómo se distribuyen los recalls y los reportes de eventos adversos graves en cuatro categorías de equipos hospitalarios entre 2018 y 2025, qué problemas se reportan con mayor frecuencia y qué señales pueden orientar la tecnovigilancia hospitalaria?**

## Preguntas específicas

### P1 — Evolución de recalls

**¿Cómo evolucionan anualmente los recalls por categoría de equipo?**

- Voy a medir la cantidad de recalls únicos por año y categoría.
- Voy a usar una línea anual por categoría.

### P2 — Estado documentado y disponibilidad de terminación

**¿Qué estados y qué cobertura de fecha de terminación presenta la descarga por categoría y año de inicio?**

- Distingo registros abiertos y clasificados, acciones completadas y terminación por la FDA. Los estados reflejan la descarga; no los uso como alertas actuales.
- Como complemento, describo el intervalo entre inicio y terminación solo entre registros con ambas fechas válidas. No lo interpreto como tiempo de reparación ni desempeño del fabricante: solo el 31,6 % tiene terminación documentada y la cobertura depende de categoría y antigüedad.
- Selecciono inicios entre 2018 y 2025; las fechas de terminación se observan hasta la extracción del 12/12/2026. No descarto cierres posteriores a 2025.

### P3 — Causas y señal de problemas

**¿Qué causas raíz de recalls aparecen con más frecuencia en cada categoría y qué proporción de sus eventos indica un problema de producto?**

- Voy a medir la frecuencia de causas raíz y la proporción de eventos con `product_problem_flag`.
- Voy a documentar cualquier agrupación manual de motivos textuales y no voy a inferir problemas específicos desde el texto de eventos.

### P4 — Perfil de severidad de eventos reportados

**¿Qué proporción de los reportes corresponde a muerte, lesión y malfuncionamiento en cada categoría?**

- Voy a calcular conteos y porcentajes dentro de cada categoría.
- Voy a usar barras apiladas al 100 % y voy a mostrar el total de reportes.

### P5 — Señal exploratoria entre ambas fuentes

**¿Qué categorías concentran simultáneamente más recalls y más eventos graves reportados?**

- Voy a comparar recalls únicos y eventos graves por categoría y año.
- Voy a interpretar el resultado como una prioridad exploratoria de revisión, sin afirmar riesgo real ni causalidad.

## Indicadores que voy a informar

1. Recalls por categoría y año.
2. Porcentaje de registros con fecha de terminación y distribución de estados documentados. La duración es un análisis complementario.
3. Porcentaje y cantidad de reportes clasificados como muerte o lesión por categoría, conservando los demás tipos en el denominador.
4. Participación de las tres causas o problemas más frecuentes.

## Criterios de calidad del resultado

- Cada figura tiene que responder una pregunta definida en este documento.
- Cada hallazgo tiene que seguir la secuencia **dato → interpretación → recomendación prudente**.
- Voy a preservar los datos crudos sin modificarlos y voy a registrar filtros, exclusiones, campos usados y fecha de extracción.
- Voy a declarar los límites: ausencia de denominador, sesgo de notificación, imposibilidad de inferir causalidad y contexto estadounidense.
