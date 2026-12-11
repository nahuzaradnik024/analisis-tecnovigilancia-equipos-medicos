# Hoja de ruta y control de avance

Este archivo es la bitácora operativa: cada etapa se marca solo después de ser
ejecutada y verificada. Las decisiones o cambios de alcance se anotan con fecha
y justificación.

| Etapa | Entregable verificable | Estado |
|---|---|---|
| 0. Diseño | Alcance y preguntas aprobadas | En curso |
| 1. Prueba de fuente | Muestra guardada, campos y volumen documentados | Completada el 2026-12-11 |
| 2. Selección | `data/codigos_producto.csv` con código, categoría y evidencia | Pendiente |
| 3. Extracción | Script, datos crudos y metadatos de descarga | Pendiente |
| 4. Calidad | Diccionario de datos y reporte de nulos/duplicados/fechas | Pendiente |
| 5. Análisis | Notebook ejecutado, KPIs y figuras | Pendiente |
| 6. Comunicación | Dashboard, slides, README final y limitaciones | Pendiente |

## Próxima acción única

Ejecutar una prueba controlada contra los dos endpoints de openFDA. Antes de
descargar el conjunto completo se verificará:

- disponibilidad y fecha de actualización;
- conteo total de recalls y coincidencia aproximada con el endpoint;
- estructura real de un recall y de un evento;
- campos necesarios para las preguntas P1–P5;
- comportamiento de la búsqueda por `product_code`;
- volumen estimado para una categoría y período.

## Registro de decisiones

| Fecha | Decisión | Motivo | Impacto |
|---|---|---|---|
| 2026-12-10 | Iniciar con cuatro categorías y período 2018–2025 | Equilibrar relevancia, comparabilidad y tamaño | Pendiente de validación API |
| 2026-12-11 | Mantener 2018–2025 y usar `product_code` | La prueba confirmó campos y filtros en ambos endpoints | Listo para seleccionar códigos |
| 2026-12-11 | No estratificar por clase de recall | El campo no está disponible junto con `product_code` en una fuente verificable | P1 y KPI 1 pasan a analizar recalls por categoría y año |
