# Validación inicial de fuentes openFDA

**Fecha de consulta:** 2026-12-11
**Método:** `src/probar_openfda.py`, sin API key, consultas de solo lectura.

## Resultado

La prueba fue exitosa. Las dos fuentes principales están disponibles y los
campos clave para responder P1, P2, P4 y P5 existen. La selección final de
los códigos FDA sigue pendiente.

| Fuente | Endpoint probado | Total informado en la prueba | Resultado |
|---|---|---:|---|
| Recalls | `/device/recall.json` | 59.989 | Disponible |
| Enforcement | `/device/enforcement.json` | 40.740 | Disponible; no será fuente principal |
| Eventos adversos | `/device/event.json` | 27.115.485 | Disponible |

Los totales pueden cambiar porque openFDA se actualiza periódicamente. No se
interpretan como el tamaño definitivo del recorte del proyecto.

## Campos confirmados

| Pregunta | Dataset | Campos que se usarán | Observación |
|---|---|---|---|
| P1: recalls por año y categoría | Recalls | `product_code`, `event_date_initiated`, `product_description`, `openfda.device_class` | `device_class` es la clasificación regulatoria del dispositivo, no la gravedad del recall. |
| P2: tiempo de cierre | Recalls | `event_date_initiated`, `event_date_terminated`, `recall_status` | Hay recalls abiertos sin fecha de terminación; se excluyen del cálculo y se informan. |
| P3: causas y problemas | Recalls / Eventos | `root_cause_description`, `reason_for_recall`, `product_problems`, `product_problem_flag` | `product_problems` es opcional; cuando no esté disponible no se inventará el problema a partir de texto. |
| P4: perfil de eventos | Eventos | `event_type`, `date_of_event`, `date_received` | `event_type` incluye valores como `Death`, `Injury` y `Malfunction`. |
| P5: cruce exploratorio | Ambos | `product_code` / `device.device_report_product_code` | La equivalencia se hará por código FDA de tres letras. |

En eventos, la información del dispositivo no está al nivel principal del
reporte: está en el arreglo `device`. Un evento puede contener más de un
dispositivo; al limpiar se conservará un registro por dispositivo seleccionado
y se registrará la cantidad de dispositivos que tenía el reporte original.

## Formatos de fecha confirmados

- Recalls: `AAAA-MM-DD`, por ejemplo `2018-06-13`.
- Eventos: `AAAAMMDD`, por ejemplo `20200304`.

Se probó el rango 2018–2025 mediante `event_date_initiated` para recalls y
`date_received` para eventos. Ambas consultas devolvieron resultados.

## Corrección de alcance: clase de recall

El endpoint de recalls no expuso un campo de severidad del recall (Clase I,
II o III). El endpoint `device/enforcement` sí contiene `classification`, pero
no contiene `product_code`, por lo que no permite el mismo recorte por
categoría FDA de manera directa. Para no hacer un cruce inseguro entre fuentes,
se elimina la comparación por clase de recall de P1 y del KPI correspondiente.
Se conserva, si aporta contexto, `openfda.device_class` como clasificación
regulatoria del dispositivo.

## Pruebas de filtros

| Filtro probado | Resultado |
|---|---:|
| Recall por `product_code:MGQ` | 14 coincidencias |
| Recall por fechas 2018–2025 | 21.906 coincidencias |
| Evento por `device.device_report_product_code:FNJ` | 1.179 coincidencias |
| Evento por `date_received` entre 2018–2025 | 16.770.691 coincidencias |

Los códigos `MGQ` y `FNJ` se usaron únicamente para comprobar la sintaxis de
la API; no son categorías elegidas para el análisis.

## Decisión resultante

Se mantiene el período **2018–2025** y la estrategia de trabajar por códigos
FDA. El próximo paso es seleccionar, con evidencia de la clasificación FDA,
los códigos concretos para bombas de infusión, ventiladores, desfibriladores y
monitores multiparamétricos. Recién después se extraerán los datos del proyecto.
