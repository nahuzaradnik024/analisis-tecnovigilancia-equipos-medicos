# Alcance y preguntas de análisis

## Problema que analizo

En este proyecto describo qué problemas, causas documentadas y tipos de eventos aparecen en los registros regulatorios de la FDA para cuatro categorías de dispositivos médicos hospitalarios. Uso dos fuentes públicas: registros de retiro o corrección de productos (recalls) y reportes de eventos adversos.

El foco está en la **señal regulatoria documentada**: qué se notificó, con qué causa declarada, qué tipo de evento fue reportado y cómo se distribuyen esos registros por categoría y año. El análisis sirve para ordenar y explorar información de tecnovigilancia desde la perspectiva de la ingeniería biomédica.

No intento medir el tiempo que un equipo permanece fuera de servicio, el tiempo de reparación, la disponibilidad hospitalaria, la tasa real de fallas ni el riesgo clínico. La API no contiene las fechas operativas de retiro y retorno de cada equipo en un hospital. Tampoco uso los registros para afirmar que un dispositivo causó un evento.

## Por qué hago este análisis

El tema está directamente relacionado con la ingeniería biomédica porque permite estudiar problemas asociados a tecnologías médicas, interpretar clasificaciones regulatorias y organizar señales que pueden ser útiles al revisar equipos, incidentes y necesidades de tecnovigilancia. El resultado no reemplaza una investigación técnica de campo: muestra qué queda documentado en las fuentes regulatorias.

## Unidad y fuentes de análisis

| Elemento | Definición |
|---|---|
| Período | Inicio de recalls y recepción de eventos entre 2018-01-01 y 2025-12-31 |
| Categorías | FRN: bombas de infusión; CBK: ventiladores continuos de uso institucional; MKJ: desfibriladores externos automáticos no vestibles; MHX: monitores fisiológicos con alarmas |
| Unidad de recall | Registro de producto identificado por `product_res_number` |
| Unidad de evento | Reporte agregado por código, año y tipo de evento; no equivale necesariamente a una persona ni a un incidente independiente |
| Fuentes | openFDA Device Recalls y openFDA Device Adverse Events (MAUDE) |
| Contexto | Registros regulatorios de Estados Unidos; no describen directamente el parque tecnológico argentino |

La extracción contiene 560 registros de producto asociados a 294 eventos regulatorios. No deduplico por `res_event_number`, porque un mismo evento regulatorio puede abarcar varios productos.

## Pregunta central

**¿Qué problemas y eventos aparecen en los registros regulatorios de cuatro categorías de dispositivos médicos hospitalarios entre 2018 y 2025, y cómo se distribuyen según la categoría y el año?**

## Preguntas específicas

### P1 — Volumen y evolución

**¿Cómo se distribuyen los registros de retiro o corrección por categoría y año de inicio?**

Informo cantidad de registros de producto y, como contexto, cantidad de eventos regulatorios distintos. No presento esos conteos como cantidad de equipos físicos.

### P2 — Problemas y causas documentadas

**¿Qué causas raíz y motivos de retiro aparecen con mayor frecuencia en cada categoría?**

Describo las etiquetas informadas por la empresa y conservo por separado las categorías de investigación o causa desconocida. No convierto un texto incompleto en una causa técnica confirmada.

### P3 — Tipos de eventos adversos

**¿Qué tipos de eventos adversos se reportan para cada categoría?**

Comparo muerte, lesión, mal funcionamiento, otros, sin respuesta y valores vacíos. El año corresponde a la recepción del reporte por la FDA, no necesariamente al momento del incidente.

### P4 — Indicador de problema de producto

**¿Qué proporción de los reportes incluye el indicador de problema de producto y cómo varía entre categorías?**

Presento el indicador `Y`, `N` y vacío como una señal declarada en el reporte. No lo interpreto como una atribución causal ni como una clasificación clínica.

### P5 — Estado del registro regulatorio

**¿Qué estados y qué cobertura de fecha de terminación aparecen en los recalls?**

Uso esta pregunta para describir la completitud y el estado documentado de la base. La fecha de terminación corresponde a la acción regulatoria, no a la reparación ni al retorno a servicio de un equipo. El intervalo entre inicio y terminación queda como descripción secundaria de los casos con ambas fechas, nunca como tiempo de arreglo.

### P6 — Lectura integrada

**¿Qué diferencias de problemas y eventos se observan entre las cuatro categorías?**

Comparo patrones descriptivos entre fuentes, sin unir un evento adverso con un recall individual y sin afirmar que una categoría sea más riesgosa. Las dos fuentes tienen unidades, coberturas y sesgos diferentes.

## Indicadores que informo

1. Registros de producto y eventos regulatorios por categoría y año.
2. Frecuencia de causas y motivos documentados en recalls.
3. Conteos y porcentajes de tipos de eventos reportados.
4. Cobertura del indicador de problema de producto.
5. Estados y cobertura de fecha de terminación de los recalls.

## Límites que forman parte de la respuesta

- Los registros son notificaciones regulatorias y reportes pasivos, no un censo de equipos ni una tasa de falla.
- No hay denominador de equipos instalados, horas de uso, pacientes expuestos ni cantidad de unidades retiradas.
- Un reporte puede incluir más de un dispositivo y los agregados no permiten identificar pacientes únicos ni duplicados clínicos.
- Los datos son de Estados Unidos y las fechas de la FDA no representan tiempos operativos de un hospital argentino.
- La ausencia de una fecha o de una causa no prueba que el problema siga activo ni que la información sea falsa; indica un campo no documentado en la descarga.

Cada conclusión del notebook debe separar **dato observado**, **interpretación permitida** y **lo que no puedo afirmar**.
