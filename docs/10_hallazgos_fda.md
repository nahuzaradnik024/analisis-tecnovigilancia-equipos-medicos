# Hallazgos que documenté con datos FDA

## Cómo leer esta síntesis

En esta síntesis reúno los resultados del recorte extraído el 12/12/2026. Hago una lectura descriptiva de registros regulatorios de Estados Unidos, no una estimación de falla, riesgo clínico ni desempeño hospitalario.

## 1. El recorte tiene dos unidades que no deben confundirse

Encontré **560 registros de producto** asociados a **294 eventos regulatorios**. Un mismo evento puede incluir más de un producto; por eso muestro ambas medidas y no interpreto los 560 registros como 560 equipos físicos ni como 560 campañas independientes.

| Categoría | Registros de producto | Eventos regulatorios |
|---|---:|---:|
| Bombas de infusión | 210 | 113 |
| Ventiladores de uso institucional | 140 | 66 |
| Desfibriladores externos automáticos | 91 | 51 |
| Monitores fisiológicos con alarmas | 119 | 64 |
| **Total** | **560** | **294** |

## 2. El volumen anual describe notificaciones, no exposición

Los registros de recall aparecen todos los años entre 2018 y 2025, con patrones diferentes según la categoría. Tomé el año de inicio de la notificación regulatoria. Un cambio anual puede reflejar notificación, clasificación o alcance de una campaña; sin datos de equipos instalados o uso no permite calcular tasas de falla ni comparar riesgo.

## 3. Las causas describen lo informado, incluso cuando la causa no está resuelta

Tomé las causas raíz de la documentación del recall. Cuando la fuente indica “en investigación por la empresa” o una causa desconocida, mantengo esa condición y no la transformo en una falla técnica confirmada. La tabla `02_causas_recalls.csv` conserva la etiqueta original, su traducción, el número de registros y su peso dentro de cada categoría.

## 4. Los eventos MAUDE son señales de reporte agregadas

Consulté los conteos MAUDE por código, año de recepción y tipo de evento. Las bombas de infusión suman 1.491.044 reportes en el recorte, seguidas por desfibriladores (123.167), ventiladores (118.804) y monitores (18.107). Estas diferencias no miden frecuencia real de falla: no tengo un denominador de exposición y un reporte puede contener más de un dispositivo.

Presento los tipos de evento y el indicador de problema de producto como composición de lo reportado. Mantengo los 100 reportes sin tipo y los 68 sin indicador en los denominadores; no los completo ni los descarto silenciosamente.

## 5. La terminación tiene cobertura parcial y significado regulatorio

Solo 177 de los 560 registros tienen fecha de terminación. La cobertura varía por categoría: 33,8% en bombas, 35,7% en ventiladores, 45,1% en desfibriladores y 12,6% en monitores. La fecha marca la terminación regulatoria por la FDA; no indica cuánto tiempo estuvo un equipo fuera de servicio ni cuánto tardó una reparación.

Los 383 registros sin fecha incluyen 378 con estado “Open, Classified” y 5 con estado “Completed”. Por lo tanto, una fecha faltante no equivale automáticamente a una acción abierta o a un problema aún activo.

## Conclusión profesional

El análisis me permite priorizar preguntas de tecnovigilancia: qué categorías y causas aparecen en los registros, cómo se distribuyen las notificaciones y qué información queda incompleta. Para evaluar seguridad clínica, disponibilidad hospitalaria o desempeño técnico necesitaría datos de exposición, parque instalado, mantenimiento y seguimiento operativo que estas fuentes no contienen.

## Evidencia navegable

- Evolución de registros y eventos regulatorios: `reports/tables/01_recalls_por_categoria_anio.csv`.
- Causas documentadas: `reports/tables/02_causas_recalls.csv`.
- Tipos de evento por año: `reports/tables/03_eventos_por_categoria_anio_tipo.csv`.
- Estado y cobertura de terminación: `reports/tables/05_estados_recalls.csv` y `06_resumen_por_categoria.csv`.
- Controles y límites: [auditoría metodológica](08_auditoria_metodologica.md).
