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
| Unidad de recalls | Registro de recall por `product_code` | El código FDA identifica una categoría regulatoria, no un modelo individual. |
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

### P2 — Duración de la resolución

**¿Cuál es la mediana de días entre el inicio y el cierre de un recall, y cómo cambia según la categoría?**

- Voy a calcular la mediana y la distribución de `fecha_cierre - fecha_inicio`.
- Voy a excluir y cuantificar fechas faltantes, negativas o no interpretables. Un recall abierto no se tratará como cerrado.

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
2. Mediana de días de cierre de recalls, junto con la cantidad de registros válidos.
3. Porcentaje y cantidad de eventos graves reportados por categoría.
4. Participación de las tres causas o problemas más frecuentes.

## Criterios de calidad del resultado

- Cada figura tiene que responder una pregunta definida en este documento.
- Cada hallazgo tiene que seguir la secuencia **dato → interpretación → recomendación prudente**.
- Voy a preservar los datos crudos sin modificarlos y voy a registrar filtros, exclusiones, campos usados y fecha de extracción.
- Voy a declarar los límites: ausencia de denominador, sesgo de notificación, imposibilidad de inferir causalidad y contexto estadounidense.
