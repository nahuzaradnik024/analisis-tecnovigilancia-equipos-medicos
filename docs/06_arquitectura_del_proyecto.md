# Arquitectura del proyecto

## Cómo organizo este análisis

Estoy construyendo este trabajo como un producto de datos pequeño, reproducible y fácil de revisar. No busco agregar complejidad innecesaria: cada decisión de estructura tiene que ayudarme a entender los datos, repetir el proceso y evitar errores antes de sacar conclusiones.

```text
data/codigos_producto.csv ─┐
                            ├── src/extraer_openfda.py ──> data/raw/
docs/alcance y decisiones ─┘                                  │
                                                               └──> data/processed/ ──> notebooks/ ──> reports/
```

## Separación de responsabilidades

| Componente | Responsabilidad |
|---|---|
| `data/codigos_producto.csv` | Guardo la configuración de las categorías y evito repetir códigos dentro del script. |
| `src/` | Mantengo la extracción y las funciones reutilizables separadas del análisis. |
| `data/raw/` | Preservo las respuestas originales sin modificarlas para poder auditar la extracción. |
| `data/processed/` | Guardo tablas limpias y agregadas listas para analizar. |
| `notebooks/` | Explico cálculos, controles y visualizaciones de manera reproducible. |
| `docs/` | Registro de alcance, decisiones, fuentes, controles de calidad y limitaciones. El material exploratorio ajeno al foco FDA queda en `docs/anexos/`. |
| `reports/` | Dejo los gráficos, dashboard y presentación destinados a comunicar resultados. |

## Principios que ya aplico

- **Reproducibilidad:** puedo repetir el procedimiento con el script y la configuración versionada. Para reproducir las mismas cifras necesito conservar la descarga: una API actualizada puede devolver otros resultados.
- **Una única fuente de configuración:** los códigos de producto viven en un CSV, no duplicados en distintas partes del código.
- **Trazabilidad:** guardo fecha, período y cantidades de cada extracción en metadatos.
- **Eficiencia:** extraigo los 560 recalls individuales, pero consulto más de 1,7 millones de eventos como agregados porque las filas crudas no agregan valor a mis preguntas.
- **Integridad de datos:** no modifico las descargas originales; limpio y transformo en una capa aparte.
- **Control de cambios:** uso Git y commits pequeños para poder revisar qué decisión o código cambió.
- **Seguridad y privacidad:** trabajo con datos públicos, no guardo claves en el repositorio y no versiono descargas innecesarias.

## Qué voy a incorporar en la siguiente etapa

Ya incorporé la auditoría local en `src/auditar_analisis.py` y las traducciones en `src/etiquetas_es.py`. Antes de renovar la extracción voy a incorporar escritura temporal, reintentos limitados y conservación de respuestas agregadas originales y sus metadatos de fuente. Dejo los hallazgos y pendientes concretos en [08_auditoria_metodologica.md](08_auditoria_metodologica.md).

## Qué significa trabajar con criterio de ingeniería de software

No necesito convertir este proyecto en una aplicación enorme. Lo aplico con decisiones concretas: requisitos escritos antes de analizar, módulos con una responsabilidad clara, validaciones antes de calcular indicadores, datos originales separados de resultados, documentación de decisiones y versiones controladas. Así el análisis queda más rápido de ejecutar, más fácil de revisar y mucho más defendible en mi portfolio.
