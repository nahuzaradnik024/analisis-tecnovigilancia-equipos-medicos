# Selección de códigos FDA

**Fecha de validación:** 2026-12-12
**Período medido:** 2018-01-01 a 2025-12-31.

## Criterio de selección

Cada categoría se representa inicialmente con **un código FDA de producto**.
El criterio fue elegir un código cuya denominación oficial coincida de manera
precisa con un equipo hospitalario de interés, evitando mezclar accesorios,
software, modelos domiciliarios o equipos implantables. Todos los códigos se
validaron en las dos fuentes del proyecto: recalls y eventos adversos.

| Categoría de análisis | Código | Denominación oficial FDA | Clase del dispositivo | Por qué se incluye |
|---|---|---|---:|---|
| Bombas de infusión | `FRN` | Pump, infusion | II | Representa la bomba de infusión general; excluye accesorios y bombas de uso muy específico. |
| Ventiladores | `CBK` | Ventilator, continuous, facility use | II | Representa ventiladores continuos para uso institucional. |
| Desfibriladores | `MKJ` | Automated external defibrillators (non-wearable) | III | Representa desfibriladores externos automáticos de uso bajo prescripción; excluye implantes y modelos vestibles. |
| Monitores multiparamétricos | `MHX` | Monitor, physiological, patient (with arrhythmia detection or alarms) | II | Representa monitores fisiológicos de paciente con alarmas, propios de la atención hospitalaria. |

## Evidencia de clasificación

- [FRN — bomba de infusión](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=FRN)
- [CBK — ventilador continuo de uso institucional](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=99)
- [MKJ — desfibrilador externo automático no vestible](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=943)
- [MHX — monitor fisiológico de paciente con alarmas](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm?ID=MHX)

La tabla reutilizable con estos códigos está en `data/codigos_producto.csv`.

## Validación de volumen

Se ejecutó `src/validar_codigos_producto.py`. Para recalls se contó por
`event_date_initiated`; para eventos, por `date_received`.

| Código | Recalls 2018–2025 | Eventos 2018–2025 |
|---|---:|---:|
| FRN | 210 | 1.491.044 |
| CBK | 140 | 118.804 |
| MKJ | 91 | 123.167 |
| MHX | 119 | 18.107 |

## Decisión de extracción

Los **560 recalls** del recorte pueden descargarse como registros individuales
para estudiar fechas, causas y tiempo de cierre.

Los eventos adversos suman más de 1,7 millones de registros. No se descargarán
fila por fila: la API se consultará por código y año para obtener tablas
agregadas de tipo de evento y el indicador de problema de producto. Este diseño
responde las preguntas del proyecto, mantiene el dashboard liviano y evita
tratar volúmenes que no aportan al objetivo.

No se interpretarán estas cantidades como tasas de falla: no existe un
denominador de equipos instalados o de usos del equipo.
