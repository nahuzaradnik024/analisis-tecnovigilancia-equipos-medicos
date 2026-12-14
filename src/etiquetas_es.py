"""Traducciones de presentación; las columnas y respuestas originales se conservan."""

CATEGORIAS = {
    'FRN': 'Bombas de infusión',
    'CBK': 'Ventiladores de uso institucional',
    'MKJ': 'Desfibriladores externos automáticos',
    'MHX': 'Monitores fisiológicos con alarmas',
}
ESTADOS = {
    'Open, Classified': 'Abierto, clasificado',
    'Completed': 'Acciones completadas',
    'Terminated': 'Terminado por la FDA',
}
TIPOS = {
    'Death': 'Muerte', 'Injury': 'Lesión', 'Malfunction': 'Mal funcionamiento',
    'Other': 'Otro', 'No answer provided': 'Sin respuesta', '': 'Sin informar',
}
CAUSAS = {
    'Component change control': 'Control de cambios de componentes',
    'Component design/selection': 'Diseño o selección de componentes',
    'Device Design': 'Diseño del dispositivo',
    'Employee error': 'Error del personal',
    'Equipment maintenance': 'Mantenimiento del equipo',
    'Error in labeling': 'Error en el etiquetado',
    'Labeling False and Misleading': 'Etiquetado falso o engañoso',
    'Labeling design': 'Diseño del etiquetado',
    'Labeling mix-ups': 'Confusión de etiquetas',
    'Mixed-up of materials/components': 'Confusión de materiales o componentes',
    'Nonconforming Material/Component': 'Material o componente no conforme',
    'Other': 'Otra causa',
    'Packaging change control': 'Control de cambios del embalaje',
    'Process change control': 'Control de cambios del proceso',
    'Process control': 'Control del proceso',
    'Process design': 'Diseño del proceso',
    'Reprocessing Controls': 'Controles de reprocesamiento',
    'Software Design Change': 'Cambio en el diseño del software',
    'Software Manufacturing/Software Deployment': 'Producción o implementación del software',
    'Software change control': 'Control de cambios del software',
    'Software design': 'Diseño del software',
    'Software design (manufacturing process)': 'Diseño del software del proceso de fabricación',
    'Software in the Use Environment': 'Software en el entorno de uso',
    'Under Investigation by firm': 'En investigación por la empresa',
    'Unknown/Undetermined by firm': 'Desconocida o no determinada por la empresa',
    'Use error': 'Error de uso',
    'Vendor change control': 'Control de cambios del proveedor',
}


def traducir(serie, equivalencias):
    """Falla ante una etiqueta nueva para evitar traducciones silenciosas incompletas."""
    valores = serie.fillna('')
    pendientes = set(valores.unique()) - set(equivalencias)
    if pendientes:
        raise ValueError(f'Etiquetas pendientes de traducción: {sorted(pendientes)}')
    return valores.map(equivalencias)
