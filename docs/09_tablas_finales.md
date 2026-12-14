# Tablas finales para comunicación

Genero las tablas con `src/preparar_tablas_finales.py`:

```powershell
python src/preparar_tablas_finales.py
```

Los archivos quedan en `reports/tables/` y están pensados para el dashboard y la presentación:

| Archivo | Uso |
|---|---|
| `01_recalls_por_categoria_anio.csv` | Evolución de recalls y eventos regulatorios |
| `02_causas_recalls.csv` | Causas documentadas y frecuencia por categoría |
| `03_eventos_por_categoria_anio_tipo.csv` | Tipos de eventos y porcentaje dentro de cada categoría-año |
| `04_indicador_problema_producto.csv` | Indicador declarado de problema de producto |
| `05_estados_recalls.csv` | Estados regulatorios documentados |
| `06_resumen_por_categoria.csv` | Tabla ejecutiva para comparar categorías |

Las tablas traducen las etiquetas para presentación, pero conservan columnas originales cuando son necesarias para auditar la procedencia. Los porcentajes son composiciones de los registros consultados; no son tasas de falla ni medidas de riesgo.
