# Hoja de ruta y control de avance

Este archivo es la bitácora operativa: cada etapa se marca solo después de ser
ejecutada y verificada. Las decisiones o cambios de alcance se anotan con fecha
y justificación.

| Etapa | Entregable verificable | Estado |
|---|---|---|
| 0. Diseño | Alcance y preguntas aprobadas | En curso |
| 1. Prueba de fuente | Muestra guardada, campos y volumen documentados | Completada el 2026-12-11 |
| 2. Selección | `data/codigos_producto.csv` con código, categoría y evidencia | Completada el 2026-12-12 |
| 3. Extracción | Script, datos crudos y metadatos de descarga | Pendiente |
| 4. Calidad | Diccionario de datos y reporte de nulos/duplicados/fechas | Pendiente |
| 5. Análisis | Notebook ejecutado, KPIs y figuras | Pendiente |
| 6. Comunicación | Dashboard, slides, README final y limitaciones | Pendiente |

## Próxima acción única

Implementar la extracción del recorte: recalls individuales y tablas agregadas
de eventos por código, año y tipo de evento. No se descargarán los eventos
crudos en bloque porque el recorte ya supera 1,7 millones de registros.

## Registro de decisiones

| Fecha | Decisión | Motivo | Impacto |
|---|---|---|---|
| 2026-12-10 | Iniciar con cuatro categorías y período 2018–2025 | Equilibrar relevancia, comparabilidad y tamaño | Pendiente de validación API |
| 2026-12-11 | Mantener 2018–2025 y usar `product_code` | La prueba confirmó campos y filtros en ambos endpoints | Listo para seleccionar códigos |
| 2026-12-11 | No estratificar por clase de recall | El campo no está disponible junto con `product_code` en una fuente verificable | P1 y KPI 1 pasan a analizar recalls por categoría y año |
| 2026-12-12 | Fijar FRN, CBK, MKJ y MHX | La clasificación FDA y la prueba de volumen son consistentes con las cuatro categorías | Listo para extracción del recorte |
