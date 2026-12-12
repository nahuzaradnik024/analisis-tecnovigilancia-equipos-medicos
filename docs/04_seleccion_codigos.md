# Selección de códigos FDA

**Fecha de validación:** 2026-12-12
**Período medido:** 2018-01-01 a 2025-12-31

## Criterio que apliqué

Represento cada categoría con **un código FDA de producto**. Elegí códigos cuya denominación oficial coincide de forma precisa con un equipo hospitalario de interés y evité mezclar accesorios, software, modelos domiciliarios o equipos implantables. Validé todos los códigos en las dos fuentes del proyecto: recalls y eventos adversos.

| Categoría de análisis | Código | Denominación oficial FDA | Clase | Criterio de inclusión |
|---|---|---|---:|---|
| Bombas de infusión | `FRN` | Pump, infusion | II | Representa la bomba de infusión general y excluye accesorios o bombas muy específicas. |
| Ventiladores | `CBK` | Ventilator, continuous, facility use | II | Representa ventiladores continuos de uso institucional. |
| Desfibriladores | `MKJ` | Automated external defibrillators (non-wearable) | III | Representa desfibriladores externos automáticos y excluye implantes y modelos vestibles. |
| Monitores multiparamétricos | `MHX` | Monitor, physiological, patient (with arrhythmia detection or alarms) | II | Representa monitores fisiológicos de paciente con alarmas, propios del ámbito hospitalario. |

## Evidencia de clasificación

- [FRN — bomba de infusión](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=FRN)
- [CBK — ventilador continuo de uso institucional](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=99)
- [MKJ — desfibrilador externo automático no vestible](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=943)
- [MHX — monitor fisiológico de paciente con alarmas](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=MHX)

Conservo esta configuración reutilizable en [data/codigos_producto.csv](../data/codigos_producto.csv).

## Validación de volumen

Ejecuté `src/validar_codigos_producto.py`. Para recalls conté por `event_date_initiated`; para eventos, por `date_received`.

| Código | Recalls 2018–2025 | Eventos 2018–2025 |
|---|---:|---:|
| FRN | 210 | 1.491.044 |
| CBK | 140 | 118.804 |
| MKJ | 91 | 123.167 |
| MHX | 119 | 18.107 |

## Decisión de extracción

Los **560 recalls** del recorte tienen un volumen que me permite estudiar registros individuales, fechas, causas y tiempo de cierre.

Los eventos adversos superan 1,7 millones de registros. Para mantener el proceso eficiente, no los descargo fila por fila: consulto la API por código y año y guardo tablas agregadas de tipo de evento e indicador de problema de producto. De esta forma respondo las preguntas del proyecto, mantengo el dashboard liviano y evito procesar información que no aporta al objetivo.

No voy a interpretar estas cantidades como tasas de falla, porque no cuento con un denominador de equipos instalados o de usos del equipo.
