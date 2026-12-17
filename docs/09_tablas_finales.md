# Tablas finales para comunicación

Genero estas tablas con `src/preparar_tablas_finales.py`:

```powershell
python src/preparar_tablas_finales.py
```

Dejo los archivos en `reports/tables/`, listos para una visualización posterior:

| Archivo | Uso |
|---|---|
| `00_ficha_recorte_fda.csv` | Fuentes, período, filtros, unidades y tamaño del recorte FDA |
| `01_recalls_por_categoria_anio.csv` | Evolución de recalls y eventos regulatorios |
| `02_causas_recalls.csv` | Causas documentadas y frecuencia por categoría |
| `03_eventos_por_categoria_anio_tipo.csv` | Tipos de eventos y porcentaje dentro de cada categoría-año |
| `04_indicador_problema_producto.csv` | Indicador declarado de problema de producto |
| `05_estados_recalls.csv` | Estados regulatorios documentados |
| `06_resumen_por_categoria.csv` | Tabla ejecutiva para comparar categorías |
| `07_perfil_categoria_fda.csv` | Perfil compacto por categoría: recalls, eventos regulatorios, cobertura de terminación, MAUDE agregado y causa más frecuente documentada |

Las tablas `00` a `07` son el conjunto principal del proyecto FDA. El material de contexto hospitalario se conserva en `reports/tables/anexos_contexto/` y no debe combinarse con estos resultados para inferir relaciones.

Traduzco las etiquetas para presentación, pero conservo columnas originales cuando son necesarias para auditar la procedencia. Los porcentajes describen la composición de los registros consultados; no son tasas de falla ni medidas de riesgo.
