"""Prepara tablas finales en español para el dashboard y la presentación."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESADOS = ROOT / 'data' / 'processed'
SALIDA = ROOT / 'reports' / 'tables'
from etiquetas_es import CATEGORIAS, ESTADOS, TIPOS, CAUSAS, traducir


def guardar(tabla: pd.DataFrame, nombre: str) -> None:
    SALIDA.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(SALIDA / nombre, index=False, encoding='utf-8-sig')


def preparar() -> dict[str, int]:
    # Cargo las tres tablas que alimentan todo el análisis.
    recalls = pd.read_csv(PROCESADOS / 'recalls_2018_2025.csv', dtype=str, keep_default_na=False)
    eventos = pd.read_csv(PROCESADOS / 'eventos_por_anio_tipo_2018_2025.csv', keep_default_na=False)
    indicador = pd.read_csv(PROCESADOS / 'indicador_problema_producto_2018_2025.csv', keep_default_na=False)

    # Agrego etiquetas en español sin borrar los valores originales.
    recalls['anio'] = pd.to_datetime(recalls['event_date_initiated']).dt.year
    recalls['categoria_es'] = traducir(recalls['product_code'], CATEGORIAS)
    recalls['estado_es'] = traducir(recalls['recall_status'], ESTADOS)
    recalls['causa_es'] = traducir(recalls['root_cause_description'], CAUSAS)
    recalls['con_fecha_terminacion'] = recalls['event_date_terminated'].ne('')

    # Tabla 1: evolución de recalls y eventos regulatorios.
    por_anio = (recalls.groupby(['categoria_es', 'product_code', 'anio'], as_index=False)
        .agg(recalls=('product_res_number', 'nunique'), eventos_regulatorios=('res_event_number', 'nunique'))
        .rename(columns={'categoria_es': 'categoria'}))
    guardar(por_anio, '01_recalls_por_categoria_anio.csv')

    # Tabla 2: causas declaradas, sin inventar agrupaciones nuevas.
    causas = (recalls.groupby(['categoria_es', 'product_code', 'root_cause_description', 'causa_es'], as_index=False)
        .agg(recalls=('product_res_number', 'nunique'), eventos_regulatorios=('res_event_number', 'nunique'))
        .sort_values(['categoria_es', 'recalls'], ascending=[True, False])
        .rename(columns={'categoria_es': 'categoria', 'root_cause_description': 'causa_original'}))
    causas['porcentaje_categoria'] = causas['recalls'] / causas.groupby('categoria').recalls.transform('sum') * 100
    guardar(causas.round({'porcentaje_categoria': 2}), '02_causas_recalls.csv')

    # Tabla 3: tipos de eventos y su porcentaje dentro de cada categoría-año.
    eventos['categoria_es'] = traducir(eventos['product_code'], CATEGORIAS)
    eventos['tipo_es'] = traducir(eventos['event_type'], TIPOS)
    eventos_final = eventos[['categoria_es', 'product_code', 'anio', 'tipo_es', 'cantidad_reportes']].rename(
        columns={'categoria_es': 'categoria', 'tipo_es': 'tipo_evento'})
    eventos_final['porcentaje_categoria_anio'] = eventos_final['cantidad_reportes'] / eventos_final.groupby(
        ['categoria', 'anio']).cantidad_reportes.transform('sum') * 100
    guardar(eventos_final.round({'porcentaje_categoria_anio': 2}), '03_eventos_por_categoria_anio_tipo.csv')

    # Tabla 4: indicador declarado de problema de producto.
    indicador['categoria_es'] = traducir(indicador['product_code'], CATEGORIAS)
    indicador['indicador_es'] = indicador['product_problem_flag'].map({'Y': 'Sí', 'N': 'No', '': 'Sin informar'})
    indicador_final = indicador[['categoria_es', 'product_code', 'indicador_es', 'cantidad_reportes']].rename(
        columns={'categoria_es': 'categoria'})
    indicador_final['porcentaje_categoria'] = indicador_final['cantidad_reportes'] / indicador_final.groupby(
        'categoria').cantidad_reportes.transform('sum') * 100
    guardar(indicador_final.round({'porcentaje_categoria': 2}), '04_indicador_problema_producto.csv')

    # Tabla 5: estados informados por la FDA.
    estados = (recalls.groupby(['categoria_es', 'product_code', 'recall_status'], as_index=False)
        .agg(recalls=('product_res_number', 'nunique'))
        .rename(columns={'categoria_es': 'categoria', 'recall_status': 'estado_original'}))
    estados['estado'] = traducir(estados['estado_original'], ESTADOS)
    guardar(estados[['categoria', 'product_code', 'estado_original', 'estado', 'recalls']],
            '05_estados_recalls.csv')

    # Tabla 6: resumen ejecutivo para las tarjetas del dashboard.
    resumen_recalls = (recalls.groupby(['categoria_es', 'product_code'], as_index=False)
        .agg(recalls=('product_res_number', 'nunique'), eventos_regulatorios=('res_event_number', 'nunique'),
             recalls_con_terminacion=('con_fecha_terminacion', 'sum'))
        .rename(columns={'categoria_es': 'categoria'}))
    resumen_recalls['cobertura_terminacion_pct'] = resumen_recalls['recalls_con_terminacion'] / resumen_recalls['recalls'] * 100
    resumen_eventos = eventos.groupby(['categoria_es', 'product_code'], as_index=False).cantidad_reportes.sum()
    resumen_eventos = resumen_eventos.rename(columns={'categoria_es': 'categoria', 'cantidad_reportes': 'reportes_eventos'})
    resumen = resumen_recalls.merge(resumen_eventos, on=['categoria', 'product_code'], how='left')
    guardar(resumen.round({'cobertura_terminacion_pct': 2}), '06_resumen_por_categoria.csv')

    return {
        '01_recalls_por_categoria_anio.csv': len(por_anio),
        '02_causas_recalls.csv': len(causas),
        '03_eventos_por_categoria_anio_tipo.csv': len(eventos_final),
        '04_indicador_problema_producto.csv': len(indicador_final),
        '05_estados_recalls.csv': len(estados),
        '06_resumen_por_categoria.csv': len(resumen),
    }


if __name__ == '__main__':
    for nombre, filas in preparar().items():
        print(f'{nombre}: {filas} filas')
