# Alcance, filtros y preguntas de análisis

## Decisión de foco

En este proyecto me concentro únicamente en señales regulatorias de la FDA. No comparo Estados Unidos con PBA, no uso ocupación hospitalaria como explicación de recalls o eventos y no intento unir un hospital con un dispositivo individual. Esas fuentes tienen poblaciones, unidades, períodos y definiciones diferentes; mezclarlas debilitaría la pregunta central.

Conservé el contexto hospitalario previamente explorado como anexo técnico. No interviene en los cálculos, visualizaciones ni conclusiones del análisis FDA.

## Problema que analizo

Describo qué se documentó en los registros regulatorios de la FDA para cuatro categorías de dispositivos de uso hospitalario. Distingo dos tipos de señal:

- **Recall:** acción regulatoria con un registro de producto, causa declarada, fechas y estado.
- **Evento adverso MAUDE:** reporte pasivo de evento, consultado aquí como conteo agregado por código, año y tipo de evento.

No sumo ni comparo ambos conteos como si fueran la misma medida. Los recalls permiten leer causas y estados de una acción regulatoria; los agregados MAUDE permiten describir la composición de los reportes recibidos.

## Población, filtros y unidad de análisis

| Decisión | Regla aplicada | Razón |
|---|---|---|
| Fuente de recalls | openFDA Device Recall | Contiene los campos para identificar el registro, su causa, fechas y estado. |
| Fuente de eventos | openFDA Device Adverse Events / MAUDE | Permite consultar conteos por código, año, tipo e indicador de problema. |
| Período | 2018-01-01 a 2025-12-31 | Fecha de inicio en recalls y fecha de recepción en MAUDE. |
| Códigos incluidos | `FRN`, `CBK`, `MKJ`, `MHX` | Códigos FDA definidos y documentados antes de analizar los resultados. |
| Unidad de recall | Un `product_res_number` | Identificador único de un registro de producto; no equivale a un equipo físico. |
| Unidad de evento | Conteo agregado por código, año y tipo | No representa pacientes únicos ni incidentes clínicos independientes. |
| Registros con terminación | Solo para describir la cobertura y la submuestra terminada | No imputo ni convierto una fecha faltante en “recall abierto”. |

La extracción contiene 560 registros de producto y 294 eventos regulatorios distintos. No se deduplica por `res_event_number`: un evento regulatorio puede abarcar varios productos y esa diferencia es informativa.

## Pregunta central

**¿Qué patrones de recalls y de reportes agregados de eventos adversos aparecen en cuatro categorías de dispositivos médicos hospitalarios de Estados Unidos entre 2018 y 2025?**

## Preguntas específicas

### P1 — ¿Cómo está compuesto el recorte?

¿Cuántos registros de producto y cuántos eventos regulatorios distintos hay por categoría? Esta pregunta fija la unidad de análisis antes de comparar volúmenes.

### P2 — ¿Cómo evolucionan los registros de recall?

¿Cómo se distribuyen los registros de producto y los eventos regulatorios por categoría y año de inicio? Se informan ambas medidas para no interpretar una campaña con varios productos como varios equipos o varios incidentes.

### P3 — ¿Qué causas quedaron documentadas en los recalls?

¿Qué causas raíz aparecen con mayor frecuencia dentro de cada categoría? Se preserva la etiqueta original y se separan “en investigación” y “desconocida” de las causas técnicas confirmadas.

### P4 — ¿Qué perfil tienen los reportes MAUDE agregados?

¿Cómo se componen los tipos de evento y el indicador declarado de problema de producto por categoría y año de recepción? Se muestran conteos, porcentajes y valores sin informar; no se interpreta como riesgo ni como causalidad.

### P5 — ¿Qué informa el estado regulatorio y qué cobertura tiene la terminación?

¿Qué estados registra la descarga y qué proporción de recalls tiene fecha de terminación? La terminación es un hito regulatorio, no reparación, disponibilidad ni retorno a servicio.

### P6 — ¿Qué síntesis comparativa es válida?

¿Qué diferencias descriptivas se observan entre las categorías sin equiparar recalls con eventos MAUDE ni inferir cuál es más riesgosa? La conclusión debe referirse a señales documentadas y a la cobertura de las fuentes.

## Lo que el análisis no responde

- Tasas de falla, riesgo relativo, seguridad clínica o desempeño de fabricantes.
- Cantidad de equipos instalados, horas de uso, pacientes expuestos o equipos afectados.
- Vínculos causales entre un recall y un evento adverso.
- Tiempos de reparación, indisponibilidad o estado operativo actual de un equipo.
- Comparaciones entre el sistema hospitalario argentino y el estadounidense.

Cada conclusión del notebook debe separar **dato observado**, **lectura descriptiva permitida** y **lo que no puede afirmarse**.
