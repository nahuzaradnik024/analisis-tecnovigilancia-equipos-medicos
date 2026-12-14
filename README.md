# Análisis de tecnovigilancia de equipos médicos

En este proyecto final analizo qué problemas, causas documentadas y tipos de eventos aparecen en los registros regulatorios de cuatro categorías de dispositivos médicos hospitalarios. Uso datos públicos de openFDA para describir señales de tecnovigilancia desde la perspectiva de la ingeniería biomédica.

## Objetivo

Busco responder qué problemas y eventos aparecen en los registros de retiro o corrección y en los reportes de eventos adversos entre 2018 y 2025, cómo se distribuyen entre las categorías elegidas y qué información queda documentada sobre su estado regulatorio. La terminación regulatoria es un contexto de la base: no representa reparación ni retorno a servicio de un equipo.

La definición completa del problema y las preguntas de análisis está en [docs/01_alcance_y_preguntas.md](docs/01_alcance_y_preguntas.md).

## Estado actual

🟡 **Análisis en curso.** El [notebook](notebooks/01_recalls_inicial.ipynb) responde las preguntas de volumen, causas, tipos de eventos, indicador de problema y estado documentado. La [auditoría metodológica](docs/08_auditoria_metodologica.md) fija los límites: no mido reparación, disponibilidad ni riesgo real. Quedan la lectura integrada, el dashboard y la comunicación final.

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
5. 🟡 Calcular indicadores, visualizar y redactar hallazgos sobre problemas y eventos con sus limitaciones.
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
