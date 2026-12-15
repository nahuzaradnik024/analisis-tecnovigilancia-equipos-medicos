"""Auditoría local de la extracción. No modifica los archivos de entrada."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def auditar(root=ROOT):
    # Leo las tablas procesadas y la configuración que define el recorte.
    carpeta = root / 'data' / 'processed'
    r = pd.read_csv(carpeta / 'recalls_2018_2025.csv', dtype=str, keep_default_na=False)
    e = pd.read_csv(carpeta / 'eventos_por_anio_tipo_2018_2025.csv', keep_default_na=False)
    p = pd.read_csv(carpeta / 'indicador_problema_producto_2018_2025.csv', keep_default_na=False)
    config = pd.read_csv(root / 'data' / 'codigos_producto.csv', keep_default_na=False)
    meta = json.loads((carpeta / 'metadatos_extraccion.json').read_text(encoding='utf8'))
    fecha_corte = pd.Timestamp(meta['fecha_extraccion_utc']).tz_localize(None).normalize()
    inicio = pd.to_datetime(r.event_date_initiated, format='%Y-%m-%d', errors='raise')
    cierre = pd.to_datetime(r.event_date_terminated.replace('', None), format='%Y-%m-%d', errors='raise')
    # Controlo la unidad de análisis y la coherencia de las fechas y estados.
    exigir(r.product_res_number.ne('').all() and r.product_res_number.is_unique, 'Clave de producto inválida')
    exigir(inicio.between('2018-01-01', '2025-12-31').all(), 'Inicio fuera del recorte')
    exigir(((cierre >= inicio) | cierre.isna()).all(), 'Duración negativa')
    exigir((cierre.dropna() <= fecha_corte).all(), 'Terminación posterior a extracción')
    exigir(set(r.recall_status) <= {'Terminated', 'Completed', 'Open, Classified'}, 'Estado inesperado')
    exigir(r.recall_status.eq('Terminated').eq(cierre.notna()).all(), 'Estado y fecha discordantes')
    codigos = set(config.product_code)
    categorias = config.set_index('product_code').categoria
    # Verifico que ninguna tabla mezcle códigos o categorías.
    for tabla in (r, e, p):
        exigir(set(tabla.product_code) == codigos, 'Códigos incompletos o inesperados')
        exigir(tabla.categoria.eq(tabla.product_code.map(categorias)).all(), 'Categoría no coincide con código')
    for tabla, claves in ((e, ['product_code', 'anio', 'event_type']), (p, ['product_code', 'product_problem_flag'])):
        exigir(not tabla.duplicated(claves).any(), 'Clave agregada repetida')
        cantidades = pd.to_numeric(tabla.cantidad_reportes, errors='raise')
        exigir(((cantidades >= 0) & cantidades.mod(1).eq(0)).all(), 'Conteos no enteros o negativos')
    exigir(set(e.event_type) <= {'Death', 'Injury', 'Malfunction', 'Other', 'No answer provided', ''}, 'Tipo inesperado')
    exigir(set(p.product_problem_flag) <= {'Y', 'N', ''}, 'Indicador inesperado')
    exigir(set(zip(e.product_code, e.anio)) == {(c, a) for c in codigos for a in range(2018, 2026)}, 'Cobertura anual incompleta')
    totales_e = e.groupby('product_code').cantidad_reportes.sum().sort_index()
    totales_p = p.groupby('product_code').cantidad_reportes.sum().sort_index()
    exigir(totales_e.equals(totales_p), 'Los dos agregados de eventos no concilian')
    # Comparo los campos usados con la respuesta cruda para detectar cambios.
    originales = [json.loads(linea)['registro'] for linea in (root / 'data' / 'raw' / 'recalls_2018_2025.jsonl').read_text(encoding='utf8').splitlines()]
    indice = {fila['product_res_number']: fila for fila in originales}
    exigir(len(indice) == len(originales) == len(r), 'Filas originales y procesadas no concilian')
    campos = ['product_code', 'res_event_number', 'event_date_initiated', 'event_date_terminated', 'recall_status', 'root_cause_description', 'reason_for_recall', 'product_description', 'recalling_firm', 'product_quantity']
    for fila in r.to_dict('records'):
        exigir(fila['product_res_number'] in indice, 'Identificador ausente en originales')
        original = indice[fila['product_res_number']]
        exigir(all(fila[k] == str(original.get(k, '')) for k in campos), 'Transformación alteró campos originales')
    exigir(r.groupby('product_code').size().to_dict() == meta['recalls_por_codigo'], 'Metadatos de recalls discordantes')
    exigir(len(e) == meta['filas_eventos_por_anio_tipo'] and len(p) == meta['filas_indicador_problema_producto'], 'Metadatos agregados discordantes')
    r['con_terminacion'] = cierre.notna()
    r['anio'] = inicio.dt.year
    r['dias'] = (cierre-inicio).dt.days
    return {
        'filas': len(r), 'eventos_regulatorios': int(r.res_event_number.nunique()),
        'estados': r.recall_status.value_counts().to_dict(),
        'sin_fecha_terminacion': int(cierre.isna().sum()),
        'minimo_dias': int(r.dias.min()), 'maximo_dias': int(r.dias.max()),
        'cobertura_por_codigo': r.groupby('product_code').agg(total=('product_res_number','size'), con_fecha=('con_terminacion','sum')).to_dict('index'),
        'cobertura_por_anio': r.groupby('anio').agg(total=('product_res_number','size'), con_fecha=('con_terminacion','sum')).to_dict('index'),
        'reportes_por_codigo': totales_e.to_dict(),
        'vacios_tipo_evento': int(e.loc[e.event_type.eq(''), 'cantidad_reportes'].sum()),
        'vacios_indicador': int(p.loc[p.product_problem_flag.eq(''), 'cantidad_reportes'].sum()),
        'nota': 'Conciliación local; no demuestra integridad histórica de la API ni unicidad de incidentes clínicos.',
    }


if __name__ == '__main__':
    resultado = auditar()
    destino = ROOT / 'data' / 'processed' / 'auditoria_analisis.json'
    destino.write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding='utf8')
    print(json.dumps(resultado, ensure_ascii=False, indent=2))
