# Calidad de datos y diccionario inicial

## Regla de unidad de análisis

Voy a analizar cada fila de recalls usando `product_res_number` como identificador único. Este campo identifica un recall de producto dentro del recorte y está presente en los 560 registros sin repeticiones.

No voy a eliminar por repetición de `res_event_number`. Ese campo representa el evento regulatorio y puede agrupar varios recalls de producto: encontré 294 valores únicos para 560 filas y 90 grupos con más de un registro. Es información de contexto, no un error de duplicación.

## Resultados de los controles

| Control | Resultado | Decisión |
|---|---:|---|
| Filas de recalls | 560 | Mantengo el recorte completo. |
| `product_res_number` vacíos | 0 | Puedo usarlo como identificador de unidad. |
| `product_res_number` repetidos | 0 | No necesito deduplicar filas. |
| `res_event_number` únicos | 294 | Lo conservo como identificador del evento regulatorio. |
| Grupos repetidos de `res_event_number` | 90 | No los elimino: pueden incluir varios recalls de producto. |
| Fecha de inicio vacía | 0 | Puedo calcular el año de inicio para P1. |
| Fecha de cierre vacía | 383 | Excluyo esos registros de la duración y reporto la cantidad válida. |
| Causa raíz vacía | 0 | Puedo describir las causas de recall sin imputación. |

## Diccionario de datos

| Campo | Origen | Uso | Regla de calidad |
|---|---|---|---|
| `categoria` | Configuración local | Agrupar los cuatro tipos de equipos | Debe coincidir con el código FDA configurado. |
| `product_code` | openFDA | Vincular recalls y eventos por categoría | Debe ser uno de FRN, CBK, MKJ o MHX. |
| `product_res_number` | openFDA | Identificador único de cada recall de producto | No puede ser vacío ni repetirse. |
| `res_event_number` | openFDA | Identificar el evento regulatorio asociado | Puede repetirse; no se usa para deduplicar. |
| `event_date_initiated` | openFDA | Año de P1 y comienzo de duración en P2 | Debe ser una fecha ISO válida. |
| `event_date_terminated` | openFDA | Final de duración en P2 | Si está vacío, no calculo duración. |
| `recall_status` | openFDA | Contextualizar recalls abiertos o cerrados | Se conserva sin convertirlo en duración. |
| `root_cause_description` | openFDA | Responder P3 sobre causas raíz | Se conserva el texto original antes de agrupar. |
| `reason_for_recall` | openFDA | Dar contexto cualitativo a P3 | Se conserva el texto original. |
| `event_type` | openFDA agregado | Responder P4 | Mantengo los valores vacíos como categoría a cuantificar. |
| `cantidad_reportes` | openFDA agregado | Conteos y porcentajes de eventos | Es un conteo agregado, no una tasa de falla. |

## Control reproducible

Agregué `src/validar_calidad.py`. El script valida columnas requeridas, la unicidad de `product_res_number`, fechas y valores vacíos críticos. No modifica ni elimina datos: solamente genera un resumen local de calidad en `data/processed/`.

```powershell
python src/validar_calidad.py
```

## Decisiones para el análisis

- Para P1, contaré un recall por cada `product_res_number` y año de inicio.
- Para P2, informo estados y cobertura de terminación. Como complemento, calculo el intervalo hasta la terminación regulatoria solo con fechas válidas y estado terminado. Los 383 sin fecha incluyen 5 con acciones completadas: no equivalen todos a recalls abiertos.
- Para P3, partiré de `root_cause_description` y documentaré cualquier agrupación de textos antes de mostrar resultados.
- Para P4, incluiré explícitamente los tipos de evento vacíos en el control de calidad antes de calcular porcentajes.

## Auditoría ampliada

Ejecuto `python src/auditar_analisis.py` para verificar también estados, fechas negativas o posteriores a la extracción, período, códigos, categorías, claves agregadas, conteos no negativos, cobertura anual y conciliación entre tablas. Comparo los campos analizados con las 560 respuestas originales: no encontré diferencias. La extracción de eventos contiene 100 reportes sin tipo y 68 sin indicador de problema; los conservo en los denominadores. Consulto los límites semánticos en [08_auditoria_metodologica.md](08_auditoria_metodologica.md).
