# Extracción inicial del recorte

**Fecha de extracción:** 2026-12-12
**Período:** 2018-01-01 a 2025-12-31
**Script:** `src/extraer_openfda.py`.

## Archivos generados localmente

| Archivo | Contenido | Filas/registros |
|---|---|---:|
| `data/raw/recalls_2018_2025.jsonl` | Respuesta cruda de recalls, preservada sin modificar | 560 |
| `data/processed/recalls_2018_2025.csv` | Campos seleccionados de recalls | 560 |
| `data/processed/eventos_por_anio_tipo_2018_2025.csv` | Conteos por categoría, código, año y tipo de evento | 130 |
| `data/processed/indicador_problema_producto_2018_2025.csv` | Conteos por indicador `Y`, `N` o vacío de problema de producto | 12 |
| `data/processed/metadatos_extraccion.json` | Fecha, período, fuentes y cantidades extraídas | — |

Los archivos descargados no se suben a GitHub: son reproducibles con el
script y están excluidos por `.gitignore`.

## Cantidad de recalls extraídos

| Código | Categoría | Registros |
|---|---|---:|
| FRN | Bombas de infusión | 210 |
| CBK | Ventiladores | 140 |
| MKJ | Desfibriladores | 91 |
| MHX | Monitores multiparamétricos | 119 |
| **Total** |  | **560** |

## Validaciones iniciales

- Los cuatro códigos tienen eventos en los ocho años del período.
- La tabla agregada contiene los tipos `Death`, `Injury`, `Malfunction`,
  `Other`, `No answer provided` y algunos valores vacíos. Los vacíos se
  conservarán y cuantificarán antes de calcular porcentajes.
- Ningún recall tiene fecha de inicio vacía.
- **383 de 560** registros de recall no tienen fecha de cierre. No es un error
  de carga: se tratarán como recalls sin cierre disponible y se excluirán del
  cálculo de duración.
- Hay **90 valores de `res_event_number` repetidos**. Antes de contar recalls
  únicos o calcular duraciones se definirá la unidad de análisis y la regla de
  deduplicación; no se eliminaron filas en esta etapa.

## Decisión de diseño confirmada

Los eventos se consultaron únicamente como tablas agregadas. El recorte
equivalente de eventos crudos supera 1,7 millones de reportes, mientras que las
tablas agregadas responden P3, P4 y P5 sin descargar información innecesaria.

La pregunta sobre causas se responderá con `root_cause_description` y
`reason_for_recall` de recalls. Para eventos, el campo disponible de forma
agregable es el indicador `product_problem_flag`, no una lista completa y
homogénea de problemas específicos.

## Próximo paso

Construir el diccionario de datos y definir la regla de deduplicación de
recalls antes de realizar KPIs, gráficos o conclusiones.
