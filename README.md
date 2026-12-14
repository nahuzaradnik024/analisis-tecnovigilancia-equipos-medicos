# Análisis de tecnovigilancia de equipos médicos

En este proyecto final analizo recalls y reportes de eventos adversos de cuatro categorías de equipos médicos hospitalarios. Uso datos públicos de openFDA para encontrar patrones que puedan orientar la tecnovigilancia, el mantenimiento preventivo y la evaluación técnica durante la compra de equipos.

## Objetivo

Busco describir cómo se distribuyen los registros de retiro o corrección y los reportes de eventos adversos entre 2018 y 2025, qué causas aparecen con más frecuencia y qué estados y fechas de terminación están documentados. La duración hasta la terminación regulatoria queda como análisis complementario, condicionado por la cobertura de la fuente.

La definición completa del problema y las preguntas de análisis está en [docs/01_alcance_y_preguntas.md](docs/01_alcance_y_preguntas.md).

## Estado actual

🟡 **Análisis en curso.** El [notebook](notebooks/01_recalls_inicial.ipynb) responde P1–P4 con etiquetas en español. Después de la [auditoría metodológica](docs/08_auditoria_metodologica.md), reformulé P2 y añadí controles de integridad y disponibilidad de fechas. Quedan P5, el refuerzo de la extracción y la preparación para Tableau.

## Estructura del repositorio

```text
├── data/
│   ├── codigos_producto.csv  # Configuración de las categorías analizadas
│   ├── raw/                  # Descargas originales; no se modifican ni versionan
│   └── processed/            # Tablas limpias y agregadas; no se versionan
├── docs/                     # Alcance, decisiones, calidad y bitácora
├── notebooks/                # Análisis reproducible
├── reports/                  # Figuras, tablas finales y presentación
└── src/                      # Extracción y funciones reutilizables
```

## Cómo estoy aplicando ingeniería de software

Organizo el análisis como un producto de datos pequeño y reproducible: separo configuración, código, datos originales, datos procesados y documentación; valido entradas antes de analizar; guardo metadatos de cada extracción; y uso Git para conservar la historia de decisiones y cambios. El detalle está en [docs/06_arquitectura_del_proyecto.md](docs/06_arquitectura_del_proyecto.md).

## Hoja de ruta

1. 🟢 Validar la API y los campos reales con una muestra pequeña.
2. 🟢 Seleccionar códigos de producto y fijar el período.
3. 🟢 Extraer recalls individuales y eventos agregados, junto con sus metadatos.
4. 🟢 Documentar calidad, diccionario de datos y regla de deduplicación.
5. 🟡 Calcular indicadores, visualizar y redactar hallazgos con sus limitaciones.
6. ⚪ Preparar dashboard, presentación y documentación final.

La bitácora con entregables y decisiones está en [docs/02_hoja_de_ruta.md](docs/02_hoja_de_ruta.md).

## Fuentes

- [openFDA Device Recalls](https://open.fda.gov/apis/device/recall/)
- [openFDA Device Adverse Events (MAUDE)](https://open.fda.gov/apis/device/event/)

Los resultados son exploratorios. Los eventos son reportes y no prueban causalidad; además, no cuento con el número de equipos instalados o usos por equipo para calcular tasas reales de falla.

## Ejecución de la extracción

Con Python 3.12 o superior:

```powershell
python src/extraer_openfda.py
```

El script descarga recalls individuales y consulta eventos como tablas agregadas por año y tipo, usando los códigos de `data/codigos_producto.csv`. Los resultados se guardan localmente en `data/raw/` y `data/processed/`; esos archivos están excluidos de Git porque se pueden reproducir con el código y no conviene versionar datos descargados.

Los resultados y los controles de la primera extracción están en [docs/05_extraccion_inicial.md](docs/05_extraccion_inicial.md).
