# Extracción inicial del recorte

**Fecha de extracción:** 2026-12-12
**Período:** 2018-01-01 a 2025-12-31
**Script ejecutado:** `src/extraer_openfda.py`

## Archivos que generé localmente

| Archivo | Contenido | Filas o registros |
|---|---|---:|
| `data/raw/recalls_2018_2025.jsonl` | Respuesta cruda de recalls, preservada sin modificar | 560 |
| `data/processed/recalls_2018_2025.csv` | Campos seleccionados de recalls | 560 |
| `data/processed/eventos_por_anio_tipo_2018_2025.csv` | Conteos por categoría, código, año y tipo de evento | 130 |
| `data/processed/indicador_problema_producto_2018_2025.csv` | Conteos por indicador `Y`, `N` o vacío de problema de producto | 12 |
| `data/processed/metadatos_extraccion.json` | Fecha, período, fuentes y cantidades extraídas | — |

No subo los archivos descargados a GitHub: se pueden reproducir con el script y están excluidos mediante `.gitignore`.

## Cantidad de recalls extraídos

| Código | Categoría | Registros |
|---|---|---:|
| FRN | Bombas de infusión | 210 |
| CBK | Ventiladores | 140 |
| MKJ | Desfibriladores | 91 |
| MHX | Monitores multiparamétricos | 119 |
| **Total** |  | **560** |

## Validaciones iniciales

- Confirmé que los cuatro códigos tienen eventos en los ocho años del período.
- La tabla agregada contiene `Death`, `Injury`, `Malfunction`, `Other`, `No answer provided` y algunos valores vacíos. Voy a conservar y cuantificar los vacíos antes de calcular porcentajes.
- Ningún recall tiene fecha de inicio vacía.
- **383 de 560** registros no tienen fecha de terminación. La revisión del 14/12/2026 distingue 378 abiertos y clasificados y 5 con acciones completadas. No interpreto automáticamente la falta de fecha como problema sin resolver; los excluyo del intervalo hasta la terminación.
- Encontré **90 valores repetidos de `res_event_number`**. Antes de contar recalls únicos o calcular duraciones voy a definir la unidad de análisis y la regla de deduplicación; en esta etapa no eliminé filas.

## Decisión de diseño confirmada

Consulté los eventos únicamente como tablas agregadas. El recorte equivalente de eventos crudos supera 1,7 millones de reportes, mientras que las tablas agregadas responden P3, P4 y P5 sin descargar información innecesaria.

Respondo la pregunta sobre problemas y causas con `root_cause_description` y `reason_for_recall` de los recalls. Para eventos, el campo disponible de forma agregable es `product_problem_flag`; no cuento con una lista completa y homogénea de problemas técnicos específicos.

## Siguiente paso

Completé el diccionario y la auditoría local; documento sus resultados y límites en [08_auditoria_metodologica.md](08_auditoria_metodologica.md).
