# Tecnovigilancia de dispositivos médicos: análisis de señales regulatorias FDA

En este proyecto analizo recalls y reportes MAUDE de cuatro categorías de dispositivos de uso hospitalario en Estados Unidos (2018–2025). Mi objetivo fue transformar registros regulatorios dispersos en un análisis trazable y útil para tecnovigilancia, aplicando criterios de análisis de datos e ingeniería biomédica.

## Objetivo

**¿Qué patrones aparecen en los recalls y reportes agregados de eventos adversos de bombas de infusión, ventiladores, desfibriladores y monitores fisiológicos?**

| Fuente | Unidad analizada | Aporta al análisis |
|---|---|---|
| openFDA Device Recall | Registro de producto (`product_res_number`) | Evolución, causas documentadas, estado y cobertura de terminación |
| openFDA Device Adverse Events / MAUDE | Conteo agregado por código, año y tipo de evento | Perfil de eventos e indicador declarado de problema |

## Qué encontré

- Encontré **560 registros de producto** asociados a **294 eventos regulatorios**. Como un evento puede incluir varios productos, separé ambas medidas y no las traté como equipos físicos ni como campañas independientes.
- Las **bombas de infusión** concentran 210 registros. Su causa más frecuente figura como “en investigación por la empresa”, así que la presento como incertidumbre documentada y no como diagnóstico técnico.
- En **monitores fisiológicos**, la causa documentada más frecuente es diseño del software (57 de 119 registros). Solo 15 tienen fecha de terminación, por lo que no generalizo una duración regulatoria para esa categoría.
- Para MAUDE trabajo con señales de notificación, no con tasas de falla: faltan datos de parque instalado, horas de uso y pacientes expuestos.

![Evolución de recalls y eventos regulatorios por categoría](reports/figures/presentacion_01_recalls_eventos.png)

## Decisiones de análisis

- Seleccioné cuatro códigos de producto FDA antes de revisar los resultados, para mantener un recorte consistente de dispositivos hospitalarios.
- Separé los recalls de los reportes MAUDE: los primeros son registros regulatorios de producto; los segundos, conteos agregados de notificaciones.
- Conservé las causas “en investigación” y “desconocida” como incertidumbre documentada. No las convertí en fallas técnicas confirmadas.
- Dejé fuera del análisis principal los datos de camas y ocupación hospitalaria. No comparten unidad de análisis ni permiten explicar recalls o eventos; los conservo como anexo exploratorio por trazabilidad.

## Cómo documenté el análisis

1. [Notebook de análisis](notebooks/01_recalls_inicial.ipynb): dejé los controles, las preguntas P1–P5, las visualizaciones y la síntesis.
2. [Hallazgos FDA](docs/10_hallazgos_fda.md): resumí la evidencia y sus límites.
3. [Alcance y filtros](docs/01_alcance_y_preguntas.md): documenté la pregunta, las fuentes, las unidades y las reglas de inclusión.
4. [Tablas finales](docs/09_tablas_finales.md): expliqué los CSV que preparé para visualización.
5. [Auditoría metodológica](docs/08_auditoria_metodologica.md): registré decisiones, controles y límites de interpretación.

## Datos y resultados

Las tablas principales están en [`reports/tables/`](reports/tables/):

| Archivo | Para qué sirve |
|---|---|
| `00_ficha_recorte_fda.csv` | Fuentes, período, filtros, unidades y tamaño del recorte |
| `01_recalls_por_categoria_anio.csv` | Evolución anual de registros de producto y eventos regulatorios |
| `02_causas_recalls.csv` | Causas documentadas y peso dentro de cada categoría |
| `03_eventos_por_categoria_anio_tipo.csv` | Perfil de tipos de evento MAUDE por año |
| `07_perfil_categoria_fda.csv` | Resumen comparativo por categoría |

Las demás tablas conservan el detalle de estados, cobertura de terminación e indicador de problema de producto. Las etiquetas visibles están en español y las columnas originales se preservan cuando aportan trazabilidad.

## Hasta dónde llega este análisis

El análisis describe señales regulatorias. No estima riesgo clínico, tasa de falla, disponibilidad hospitalaria ni tiempos de reparación. La fecha de terminación corresponde al cierre regulatorio de la FDA, no al retorno a servicio de un equipo.

Conservé el trabajo previo sobre ocupación hospitalaria de EE. UU. y comparación con PBA como [anexo exploratorio](docs/anexos/README.md), separado de los datos, gráficos y conclusiones del proyecto FDA.

## Reproducibilidad

```powershell
python -m pip install -r requirements.txt
python src/validar_calidad.py
python src/auditar_analisis.py
python src/preparar_tablas_finales.py
```

Para renovar la extracción desde la API:

```powershell
python src/extraer_openfda.py
```

No versioné las descargas porque la API cambia con el tiempo. Dejé los scripts y controles necesarios para repetir el proceso con un nuevo corte y revisar su consistencia.
