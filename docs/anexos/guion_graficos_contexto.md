# Guion breve para los gráficos

## 1. Qué estoy analizando

Primero separo dos cosas: los **recalls** son acciones regulatorias iniciadas por la FDA, mientras que los registros **MAUDE** son reportes de eventos adversos. No los sumo como si fueran la misma medida.

Entre 2018 y 2025 encontré 560 recalls en las cuatro categorías. Las bombas de infusión concentran 210, los ventiladores 140, los monitores 119 y los desfibriladores 91. En MAUDE, las bombas tienen 1.491.044 reportes, muy por encima del resto.

Mi lectura es que las bombas merecen un análisis propio. Por su función clínica, se utilizan para administrar medicamentos y soluciones de forma continua, por lo que es razonable que tengan mucha presencia en los reportes. Pero estos datos no me permiten calcular una tasa real de falla: no conozco cuántas bombas están instaladas ni cuántas horas funcionaron.

## 2. Qué pasó durante la pandemia en EE.UU.

En la tabla hospitalaria, para 2020 uso solamente desde el 15 de julio porque antes la cobertura estatal es incompleta.

- 2020: ocupación promedio de internación **69,0%**, unas **776.463 camas reportadas** y unas **67.553 camas ocupadas por COVID**.
- 2021: ocupación promedio de internación **73,9%**, unas **778.611 camas reportadas** y unas **60.351 camas ocupadas por COVID**.
- 2022: la ocupación subió a **75,8%**, mientras las camas ocupadas por COVID bajaron a unas **43.971**.

Yo lo interpreto así: la presión hospitalaria no dependió solamente de COVID. En 2020 y 2021 hubo una fuerte utilización de camas, pero después la ocupación siguió alta aunque bajaron las camas ocupadas específicamente por COVID.

## 3. Cómo relaciono esto con los dispositivos

En ventiladores, comparo la evolución de recalls, reportes MAUDE y ocupación hospitalaria con un índice base 2020=100. La lectura es contextual: durante los años de mayor presión hospitalaria también aparecen cambios en los registros de ventiladores, pero no puedo afirmar que la ocupación haya causado esos recalls o eventos.

En bombas de infusión hago la misma comparación. El volumen de MAUDE es mucho mayor y aumenta fuertemente en 2022. No lo presento automáticamente como un aumento real de fallas: puede estar influido por cambios en la notificación, duplicados, campañas de reporte o modificaciones en la forma de registrar los eventos. Lo uso como señal para investigar, no como prueba definitiva.

## 4. Comparación con PBA

En 2020, la ocupación calculada fue **67,83% en PBA** y **69,03% en EE.UU.** En 2021 fue **69,37% en PBA** y **73,88% en EE.UU.**

La comparación me sirve para observar que ambos sistemas tuvieron una caída o tensión durante la pandemia y luego una recuperación. No comparo directamente el número de camas porque PBA informa días-cama disponibles y EE.UU. informa camas hospitalarias reportadas; son unidades y coberturas distintas.

Mi conclusión personal es que la ocupación hospitalaria ayuda a poner los registros de la FDA en contexto, especialmente para ventiladores y bombas, pero no reemplaza un análisis de exposición o tasa de fallas. Para eso necesitaría saber cuántos equipos estaban instalados y cuánto se usaron.
