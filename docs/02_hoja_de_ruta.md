# Hoja de ruta y control de avance

Este archivo es la bitácora operativa: cada etapa se marca solo después de ser
ejecutada y verificada. Las decisiones o cambios de alcance se anotan con fecha
y justificación.

| Etapa | Entregable verificable | Estado |
|---|---|---|
| 0. Diseño | Alcance y preguntas aprobadas | En curso |
| 1. Prueba de fuente | Muestra guardada, campos y volumen documentados | Completada el 2026-12-11 |
| 2. Selección | `data/codigos_producto.csv` con código, categoría y evidencia | Completada el 2026-12-12 |
| 3. Extracción | Script, datos crudos y metadatos de descarga | Completada el 2026-12-12 |
| 4. Calidad | Diccionario de datos y reporte de nulos/duplicados/fechas | En curso |
| 5. Análisis | Notebook ejecutado, KPIs y figuras | Pendiente |
| 6. Comunicación | Dashboard, slides, README final y limitaciones | Pendiente |

## Próxima acción única

Definir la unidad de análisis y la regla de deduplicación de recalls, luego
documentar el diccionario de datos y las reglas de calidad aplicadas.

## Registro de decisiones

| Fecha | Decisión | Motivo | Impacto |
|---|---|---|---|
| 2026-12-10 | Iniciar con cuatro categorías y período 2018–2025 | Equilibrar relevancia, comparabilidad y tamaño | Pendiente de validación API |
| 2026-12-11 | Mantener 2018–2025 y usar `product_code` | La prueba confirmó campos y filtros en ambos endpoints | Listo para seleccionar códigos |
| 2026-12-11 | No estratificar por clase de recall | El campo no está disponible junto con `product_code` en una fuente verificable | P1 y KPI 1 pasan a analizar recalls por categoría y año |
| 2026-12-12 | Fijar FRN, CBK, MKJ y MHX | La clasificación FDA y la prueba de volumen son consistentes con las cuatro categorías | Listo para extracción del recorte |
| 2026-12-12 | Extraer recalls individuales y eventos agregados | El volumen de eventos crudos supera 1,7 millones | Datos locales listos para limpieza |
