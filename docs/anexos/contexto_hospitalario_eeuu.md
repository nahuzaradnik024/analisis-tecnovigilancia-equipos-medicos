# Contexto hospitalario de EE.UU.

## Para qué lo agrego

Agrego un contexto de ocupación y capacidad hospitalaria de Estados Unidos para leer los resultados de la FDA junto con el escenario sanitario de ese país. No intento demostrar que la ocupación cause recalls o reportes de eventos: la FDA no informa hospital donde se usó el equipo, unidades instaladas, horas de uso ni pacientes expuestos.

## Fuente y recuperación

- Fuente original: **U.S. Department of Health & Human Services (HHS), HealthData.gov**, “COVID-19 Reported Patient Impact and Hospital Capacity by State Timeseries”.
- Cobertura: registros diarios agregados por estado desde 2020; el conjunto dejó de actualizarse después del 3 de mayo de 2024.
- Recuperación: el endpoint histórico de HealthData.gov fue retirado. Se utilizó la API histórica de Delphi, que documenta que es un espejo del conjunto de HHS y conserva el corte del 3 de mayo de 2024.
- Referencias: [ficha oficial en Data.gov](https://catalog.data.gov/dataset/covid-19-reported-patient-impact-and-hospital-capacity-by-state-timeseries) y [documentación de la API espejo de Delphi](https://github.com/cmu-delphi/delphi-epidata/blob/dev/docs/api/covid_hosp.md).
- No se publican los registros estatales sin procesar. Se conserva el resultado nacional diario y mensual para que el repositorio sea liviano y reproducible mediante `src/preparar_contexto_hospitalario.py`.

## Filtrado y cálculo

1. Descargo los estados y territorios disponibles para 2020-01-01 a 2024-05-03.
2. Sumo camas y pacientes reportados por estado para obtener una vista nacional diaria.
3. Calculo ocupación como numerador / denominador de HHS, no como promedio simple de porcentajes estatales.
4. Promedio los días dentro de cada mes.
5. Para la comparación anual uso desde el 15/07/2020 y meses con al menos 45 jurisdicciones reportando. Esto evita presentar enero-junio de 2020 como si tuviera cobertura nacional completa.

## Archivos para Tableau

- `data/processed/anexos_contexto/hhs_hospitales_eeuu_diario.csv`: serie nacional diaria.
- `reports/tables/anexos_contexto/hospitales_eeuu_mensual.csv`: serie mensual con cobertura, camas, pacientes COVID y ocupación.
- `reports/tables/anexos_contexto/comparacion_fda_pba_eeuu.csv`: tabla anual 2020-2024 que combina contexto EE.UU., métricas FDA y métricas PBA.
- `reports/tables/anexos_contexto/correlaciones_exploratorias.csv`: asociaciones Pearson y Spearman con n=5 años.

## Cómo presentarlo

El gráfico principal recomendado es una serie mensual de ocupación de internación y ocupación de UCI, con una banda o anotación de COVID. Como segundo gráfico se puede mostrar la ocupación de EE.UU. junto con recalls/eventos de ventiladores en paneles separados o con índices base 2020=100.

La comparación con PBA es descriptiva e internacional: las definiciones, coberturas y unidades no son idénticas. Sirve para mostrar contextos, no para afirmar que ambos sistemas sean equivalentes ni que exista una relación causal entre camas y tecnovigilancia.

## Límites que mantengo

- HHS advierte que no aplica un ajuste estadístico completo por falta de respuesta o datos faltantes.
- La capacidad reportada refleja camas informadas y habilitadas/atendidas, no necesariamente todas las camas físicas.
- El período comparable termina en abril de 2024 para HHS, mientras la serie FDA llega a 2025.
- Las correlaciones tienen solo cinco observaciones anuales y no son evidencia de causalidad. Se incluyen como exploración visual para orientar la presentación.
