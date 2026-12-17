# Hoja de ruta y control de avance

Uso esta hoja para avanzar en orden y comprobar cada entregable antes de interpretar resultados.

**Estados:** 🟢 completada · 🟡 en curso · ⚪ pendiente

| Etapa | Entregable | Estado |
|---|---|---|
| 0. Definición | Problema, alcance, preguntas y límites alineados con registros regulatorios | 🟢 Completada · 2026-12-14 |
| 1. Prueba de fuente | Muestra guardada y campos reales comprobados | 🟢 Completada · 2026-12-11 |
| 2. Selección | Cuatro códigos FDA documentados y validados | 🟢 Completada · 2026-12-12 |
| 3. Extracción | Recalls individuales, agregados de eventos y metadatos | 🟢 Completada · 2026-12-12 |
| 4. Calidad | Unidades, nulos, fechas, estados y consistencia auditados | 🟢 Completada · 2026-12-14 |
| 5. Análisis | Notebook FDA con P1–P5 y síntesis comparativa | 🟢 Completada · 2026-12-17 |
| 6. Comunicación | README, hallazgos, tablas trazables y revisión de portfolio | 🟡 En curso |
| 7. Tableau | Dashboard sobre las tablas FDA principales | ⚪ Pendiente · se realizará como proyecto de aprendizaje separado |

## Orden de trabajo que voy a seguir

1. Mantener la extracción reproducible y validar que cada tabla corresponda a las preguntas.
2. Responder P1 y P2: composición y evolución de recalls y eventos regulatorios.
3. Responder P3: causas documentadas sin convertir incertidumbre en diagnóstico técnico.
4. Responder P4: perfil de eventos MAUDE y del indicador de problema de producto.
5. Responder P5: estado y cobertura de terminación como contexto de calidad del registro.
6. Integrar los hallazgos sin mezclar unidades ni inferir causalidad.
7. Comunicar el recorte y los resultados en README, síntesis y tablas trazables.
8. Construir un dashboard solamente cuando pueda documentar su diseño y sus decisiones de visualización.

## Decisión de alcance

El proyecto no mide mantenimiento hospitalario ni disponibilidad de equipos. El contexto de ocupación hospitalaria EE.UU.–PBA se conserva en `docs/anexos/` como trabajo exploratorio separado y no interviene en las conclusiones FDA. Si en el futuro quiero estudiar camas, reparación o disponibilidad, lo trataré como otro proyecto con otra fuente y otras preguntas.
