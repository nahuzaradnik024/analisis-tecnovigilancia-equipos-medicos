# Análisis de tecnovigilancia de dispositivos médicos

## Qué analizo

Analizo qué problemas y eventos aparecen en registros regulatorios de la FDA para cuatro categorías de dispositivos médicos entre 2018 y 2025:

- Bombas de infusión (`FRN`)
- Ventiladores de uso institucional (`CBK`)
- Desfibriladores externos automáticos (`MKJ`)
- Monitores fisiológicos con alarmas (`MHX`)

Uso dos fuentes de openFDA: recalls y reportes de eventos adversos.

## Pregunta central

**¿Qué problemas y eventos aparecen en los registros regulatorios y cómo se distribuyen por categoría y año?**

El análisis es descriptivo. No mide reparación, disponibilidad hospitalaria, tasa real de fallas ni riesgo clínico.

## Qué contiene

- 560 registros de producto en recalls.
- 294 eventos regulatorios distintos.
- Reportes adversos consultados como conteos agregados.
- Causas, tipos de eventos, estados y cobertura de fechas.

## Estructura

```text
data/       configuración y datos locales
docs/       alcance, decisiones y controles
notebooks/  análisis reproducible
reports/    tablas finales y figuras
src/        extracción, auditoría y preparación
```

## Cómo reproducirlo

Desde la raíz del proyecto:

```powershell
python -m pip install -r requirements.txt
python src/validar_calidad.py
python src/auditar_analisis.py
python src/preparar_tablas_finales.py
```

Para volver a consultar la API:

```powershell
python src/extraer_openfda.py
```

El notebook principal es [notebooks/01_recalls_inicial.ipynb](notebooks/01_recalls_inicial.ipynb). La vista HTML queda como salida local.

## Tablas para Tableau

Las tablas listas para visualizar están en [reports/tables](reports/tables). La guía de las tablas FDA está en [docs/09_tablas_finales.md](docs/09_tablas_finales.md).

También se incorporó el contexto hospitalario de EE.UU. de HHS para 2020-2024. Las tablas para Tableau están en `reports/tables/07_hospitales_eeuu_mensual.csv`, `08_comparacion_fda_pba_eeuu.csv` y `09_correlaciones_exploratorias.csv`. La metodología y sus límites están en [docs/10_contexto_hospitalario_eeuu.md](docs/10_contexto_hospitalario_eeuu.md). Esta capa no vincula hospitales con dispositivos individuales ni permite afirmar causalidad.

## Límites importantes

- Son registros regulatorios y reportes pasivos, no un censo de equipos.
- No hay denominador de equipos instalados ni de pacientes expuestos.
- Un reporte puede incluir más de un dispositivo.
- Los datos son de Estados Unidos.
- La terminación de un recall es regulatoria; no es una fecha de reparación hospitalaria.

## Estado

La etapa de Visual Studio Code está cerrada: alcance, extracción, auditoría, notebook y tablas finales están listos. El siguiente paso es construir el dashboard en Tableau Public.
