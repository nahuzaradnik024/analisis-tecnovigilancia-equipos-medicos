# Validación inicial de fuentes openFDA

**Fecha de consulta:** 2026-12-11
**Método:** ejecuté `src/probar_openfda.py` sin API key y con consultas de solo lectura.

## Resultado de la prueba

La prueba fue exitosa. Confirmé que las dos fuentes principales tienen los campos necesarios para responder las preguntas P1, P2, P4 y P5.

| Fuente | Endpoint probado | Total informado en la prueba | Resultado |
|---|---|---:|---|
| Recalls | `/device/recall.json` | 59.989 | Disponible |
| Enforcement | `/device/enforcement.json` | 40.740 | Disponible, pero no lo usaré como fuente principal |
| Eventos adversos | `/device/event.json` | 27.115.485 | Disponible |

Los totales pueden cambiar porque openFDA se actualiza periódicamente. Por eso no los tomo como el tamaño definitivo del recorte.

## Campos confirmados

| Pregunta | Dataset | Campos que voy a usar | Observación |
|---|---|---|---|
| P1: recalls por año y categoría | Recalls | `product_code`, `event_date_initiated`, `product_description`, `openfda.device_class` | `device_class` es la clasificación regulatoria del dispositivo, no la gravedad del recall. |
| P2: tiempo de cierre | Recalls | `event_date_initiated`, `event_date_terminated`, `recall_status` | Hay recalls abiertos sin fecha de terminación; los excluiré del cálculo y los informaré. |
| P3: causas y señal de problema | Recalls / eventos | `root_cause_description`, `reason_for_recall`, `product_problem_flag` | No voy a crear categorías inventadas a partir de `product_problems`, que es opcional. |
| P4: perfil de eventos | Eventos | `event_type`, `date_of_event`, `date_received` | `event_type` incluye valores como `Death`, `Injury` y `Malfunction`. |
| P5: cruce exploratorio | Ambos | `product_code` / `device.device_report_product_code` | Voy a vincular las fuentes por el código FDA de tres letras. |

En los eventos, la información del dispositivo está dentro del arreglo `device`, no en el nivel principal del reporte. Un evento puede contener más de un dispositivo; voy a conservar esa condición al limpiar e interpretar los resultados.

## Formatos de fecha y filtros

- Recalls: `AAAA-MM-DD`, por ejemplo `2018-06-13`.
- Eventos: `AAAAMMDD`, por ejemplo `20200304`.
- Probé 2018–2025 mediante `event_date_initiated` para recalls y `date_received` para eventos; ambas consultas devolvieron resultados.

| Filtro probado | Resultado |
|---|---:|
| Recall por `product_code:MGQ` | 14 coincidencias |
| Recall por fechas 2018–2025 | 21.906 coincidencias |
| Evento por `device.device_report_product_code:FNJ` | 1.179 coincidencias |
| Evento por `date_received` entre 2018–2025 | 16.770.691 coincidencias |

Usé `MGQ` y `FNJ` solamente para comprobar la sintaxis de la API; no forman parte de las categorías elegidas.

## Ajuste de alcance

El endpoint de recalls no expuso una clase de gravedad del recall (I, II o III). El endpoint `device/enforcement` sí contiene `classification`, pero no contiene `product_code`, así que no permite aplicar el mismo recorte por categoría FDA de manera directa. Para evitar un cruce inseguro entre fuentes, eliminé la comparación por clase de recall de P1 y del indicador correspondiente. Puedo conservar `openfda.device_class` solo como clasificación regulatoria del dispositivo cuando aporte contexto.

## Revisión posterior del significado de los campos

La prueba inicial confirmó disponibilidad, pero no bastaba para interpretar el tiempo de terminación. En la auditoría del 14/12/2026 distinguí acciones completadas de terminación por la FDA y reformulé P2. Las fichas oficiales individuales también muestran clase del recall, aunque esa información no está en la tabla procesada; incorporarla exigiría un enriquecimiento verificable. Documento fuentes, casos comprobados y limitaciones en [08_auditoria_metodologica.md](08_auditoria_metodologica.md).
