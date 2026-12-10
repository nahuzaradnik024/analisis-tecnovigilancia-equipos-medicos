# Análisis de tecnovigilancia de equipos médicos

Proyecto final de análisis de datos aplicado a ingeniería clínica. Estudia
recalls y reportes de eventos adversos de dispositivos médicos publicados por
openFDA (EE. UU.) para producir evidencia exploratoria que ayude a priorizar
la vigilancia, el mantenimiento preventivo y la evaluación de compra.

## Objetivo

Describir cómo se distribuyen los recalls y los eventos adversos reportados en
cuatro categorías de equipos hospitalarios, qué problemas se reportan con más
frecuencia y cuánto demoran en cerrarse los recalls.

La definición precisa del problema y las preguntas están en
[`docs/01_alcance_y_preguntas.md`](docs/01_alcance_y_preguntas.md).

## Estado del proyecto

**Etapa actual:** diseño. Aún no se descargaron ni analizaron datos; por lo
tanto, este repositorio no contiene hallazgos ni conclusiones.

## Estructura

```text
├── data/
│   ├── raw/          # Descargas originales; no se modifican
│   └── processed/    # Tablas limpias y agregadas
├── docs/             # Alcance, decisiones y bitácora
├── notebooks/        # Análisis reproducible
├── reports/          # Figuras, tablas finales y slides
└── src/              # Extracción y funciones reutilizables
```

## Hoja de ruta

1. Validar la API y los campos reales con una muestra pequeña.
2. Seleccionar códigos de producto y fijar el período.
3. Extraer y conservar datos crudos con metadatos de descarga.
4. Limpiar, documentar calidad y construir tablas analíticas.
5. Calcular KPIs, visualizar y redactar hallazgos con limitaciones.
6. Preparar dashboard, slides y documentación de entrega.

## Fuentes previstas

- [openFDA Device Recalls](https://open.fda.gov/apis/device/recall/)
- [openFDA Device Adverse Events (MAUDE)](https://open.fda.gov/apis/device/event/)

Los resultados serán exploratorios: los eventos son reportes, no una prueba de
causalidad, y no existe un denominador de equipos instalados para calcular tasas
de falla.
