# Hoja de ruta y control de avance

Uso esta hoja como bitácora operativa. Marco una etapa como completada únicamente cuando ejecuté y verifiqué su entregable; también dejo registradas las decisiones que cambian el alcance o la forma de trabajar.

**Estados:** 🟢 completada · 🟡 en curso · ⚪ pendiente

| Etapa | Entregable verificable | Estado |
|---|---|---|
| 0. Diseño | Alcance, preguntas y criterios de interpretación documentados | 🟡 En curso |
| 1. Prueba de fuente | Muestra guardada, campos y volumen documentados | 🟢 Completada · 2026-12-11 |
| 2. Selección | `data/codigos_producto.csv` con código, categoría y evidencia | 🟢 Completada · 2026-12-12 |
| 3. Extracción | Script, datos crudos y metadatos de descarga | 🟢 Completada · 2026-12-12 |
| 4. Calidad | Diccionario de datos y reporte de nulos, duplicados y fechas | 🟢 Completada · 2026-12-12 |
| 5. Análisis | Notebook ejecutado, indicadores y figuras | ⚪ Pendiente |
| 6. Comunicación | Dashboard, slides, README final y limitaciones | ⚪ Pendiente |

## Próxima acción

Antes de calcular indicadores, voy a definir la unidad de análisis y la regla de deduplicación de recalls. Después voy a documentar el diccionario de datos y las reglas de calidad aplicadas.

## Decisiones registradas

| Fecha | Decisión | Motivo | Impacto |
|---|---|---|---|
| 2026-12-10 | Inicié el recorte con cuatro categorías y el período 2018–2025 | Busqué equilibrar relevancia, comparabilidad y tamaño | Quedó pendiente de validación por API |
| 2026-12-11 | Mantuve 2018–2025 y usé `product_code` | La prueba confirmó campos y filtros en ambos endpoints | Pude seleccionar los códigos |
| 2026-12-11 | No voy a estratificar por clase de recall | El campo no está disponible junto con `product_code` en una fuente verificable | P1 analiza recalls por categoría y año |
| 2026-12-12 | Fijé FRN, CBK, MKJ y MHX | La clasificación FDA y la prueba de volumen coinciden con las cuatro categorías | Dejé listo el recorte para extracción |
| 2026-12-12 | Extraje recalls individuales y eventos agregados | El volumen de eventos crudos supera 1,7 millones | Dejé los datos locales listos para limpieza |
| 2026-12-12 | Definí `product_res_number` como unidad de análisis | Es único en las 560 filas; `res_event_number` puede agrupar varios recalls de producto | No elimino filas por repetición de evento regulatorio |
