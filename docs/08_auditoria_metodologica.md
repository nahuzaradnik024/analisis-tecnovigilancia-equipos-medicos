# Auditoría metodológica y técnica

Revisé el proyecto el 14/12/2026: código de extracción y validación, respuestas originales, tablas procesadas, documentación, cálculos y gráficos. Mantengo el recorte extraído el 12/12/2026. No reemplacé la descarga por datos actuales.

## Conclusión

El proyecto es útil para describir problemas, causas documentadas y tipos de eventos presentes en registros regulatorios. Corrijo la interpretación de terminación regulatoria y la presentación de causas en investigación. No uso el recorte para medir reparación hospitalaria, disponibilidad, riesgo real ni estado operativo actual. La aritmética de duración era correcta, pero queda como contexto secundario de la fuente y no como objetivo del proyecto.

## Qué comprobé localmente

- Los 560 números de retiro/corrección son únicos y corresponden a 294 eventos regulatorios; los campos analizados coinciden con los originales.
- No encontré fechas inválidas, intervalos negativos ni terminaciones posteriores a la extracción. Los inicios están en 2018–2025. El intervalo observado va de 112 a 2.460 días calendario.
- Hay 177 registros terminados, 378 abiertos y clasificados y 5 con acciones completadas. Solo los terminados tienen fecha de terminación; los 383 sin fecha no equivalen a 383 problemas sin resolver.
- Los dos agregados de eventos concilian por código: FRN 1.491.044, CBK 118.804, MKJ 123.167 y MHX 18.107. Las claves agregadas son únicas y están presentes los 32 pares código-año. La conciliación local no verifica la unicidad de incidentes clínicos ni recupera campos ausentes de la API.
- Mantengo los 100 reportes sin tipo y los 68 sin indicador de problema en los denominadores. No completo causas técnicas cuando la etiqueta dice investigación o desconocida.

## Cobertura de terminación

| Categoría | Registros | Con fecha | Cobertura |
|---|---:|---:|---:|
| Bombas de infusión | 210 | 71 | 33,8 % |
| Ventiladores de uso institucional | 140 | 50 | 35,7 % |
| Desfibriladores externos automáticos | 91 | 41 | 45,1 % |
| Monitores fisiológicos con alarmas | 119 | 15 | 12,6 % |
| Total | 560 | 177 | 31,6 % |

Los inicios de 2024 y 2025 no tienen terminaciones documentadas en esta descarga. Los registros recientes tuvieron menos tiempo de seguimiento. Además, condicionar el cálculo a que exista terminación selecciona acciones que ya finalizaron. No presento la mediana de esa submuestra como tiempo esperado de todos los casos, ni trato automáticamente los faltantes como observaciones censuradas fiables para un análisis de supervivencia.

## Por qué pueden aparecer varios años

La fecha de inicio corresponde al comienzo de la notificación por la empresa; la terminación corresponde a la determinación de la FDA de dar por finalizada la acción. Son hitos regulatorios de una campaña, no fechas de reparación de un equipo individual. Lo contrasté con el [diccionario de campos](https://open.fda.gov/fields/devicerecall_reference.pdf).

Verifiqué dos casos largos en fichas oficiales: [Aestiva 7900, Z-0115-2020](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=175184), iniciado el 19/07/2019 y terminado el 13/04/2026 (2.460 días); y [Alaris, Z-1768-2019](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfres/res.cfm?id=171046), iniciado el 13/04/2018 y terminado el 26/12/2023 (2.083 días). Coinciden con nuestra descarga. Verificar dos fichas no valida individualmente los 560 casos.

La [auditoría GAO-26-107619](https://files.gao.gov/reports/GAO-26-107619/index.html) documenta retrasos entre completar acciones y su terminación por la FDA, incluyendo esperas de meses a años. No atribuyo nuestros casos concretos a esas demoras sin evidencia individual. Tampoco comparo sus días hábiles con nuestros días calendario.

La [página general de openFDA](https://open.fda.gov/apis/device/recall/) advierte contra usar estos datos para seguir el ciclo de vida de un recall y menciona estados no actualizados en informes de cumplimiento. El diccionario específico sí describe actualización al terminar. Registro esta inconsistencia documental, conservo la fecha de extracción y evito asumir actualidad operacional del estado. No concluyo que toda la base sea inútil, ni que un faltante pruebe negligencia en su actualización.

## Revisión de las preguntas

| Pregunta | Evaluación y ajuste |
|---|---|
| P1 | Los conteos son correctos como registros de producto. Agrego conteos de eventos regulatorios para mostrar el efecto de campañas con varios productos. |
| P2 | Las causas y motivos se describen tal como están documentados. Distingo investigación/desconocida de una causa técnica confirmada. |
| P3 | Muestro conteos, porcentajes y denominadores; el año corresponde a recepción por la FDA. No identifico pacientes únicos con agregados. |
| P4 | Presento `Y`, `N` y vacío como indicador declarado de problema de producto, sin atribución causal. |
| P5 | El estado y la cobertura de terminación describen la información disponible en la descarga. La duración no es tiempo de reparación. |
| P6 | Integro diferencias entre categorías sin unir eventos adversos con recalls individuales ni afirmar riesgo relativo. |

Mantengo los códigos por su relevancia y documento sus límites: un código no cubre necesariamente toda una familia comercial. El Aestiva 7900 demuestra que CBK incluye sistemas de anestesia. No elijo categorías por tener más cierres después de observar resultados. Si la pregunta principal fuera eficacia o tiempo de reparación, necesitaría registros de mantenimiento y acciones de campo, con fechas operativas verificables.

## Revisión de ingeniería de software

Incorporé `src/auditar_analisis.py`, invocado desde el notebook, y `src/etiquetas_es.py`, que exige traducción para cada etiqueta nueva. El notebook localiza la raíz desde la carpeta del proyecto o desde notebooks. Los valores originales se mantienen en los archivos fuente; las tablas, interpretaciones y gráficos se presentan en español. Hice visibles los valores extremos del gráfico de duración.

El extractor actual usa límites de tiempo y paginación, pero todavía escribe directamente en los archivos finales, no tiene reintentos acotados ni guarda las respuestas JSON originales de los agregados de eventos. Tampoco registra la versión de la fuente por cada consulta. Los metadatos de consolidación representan la ejecución y no garantizan una fotografía simultánea de una API mutable. Antes de renovar la descarga voy a agregar guardado temporal y reemplazo al completar, control de totales por consulta, respuestas originales y registro de actualización de la fuente. No afirmo que esos controles ya estén implementados.

Un CSV conservado es auditable localmente; repetir la consulta de una API que cambia puede producir otras cifras. Las consultas agregadas permiten este análisis descriptivo, pero no inspeccionar duplicados clínicos ni solapamientos de reportes entre códigos. Las limitaciones generales están documentadas por [openFDA para eventos adversos](https://open.fda.gov/apis/device/event/).

## Próximos pasos

La lectura integrada y las tablas conciliadas ya están organizadas para el recorte FDA. Antes de renovar una descarga, voy a reforzar la extracción con escritura temporal, reintentos acotados, respuestas agregadas originales y metadatos por consulta. El dashboard de Tableau queda como una etapa posterior de aprendizaje: deberá consumir solo las tablas FDA principales y conservar las mismas unidades, filtros y límites documentados.
