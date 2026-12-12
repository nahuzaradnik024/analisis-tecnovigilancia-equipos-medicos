"""Valida la tabla de recalls antes del análisis.

Uso:
    python src/validar_calidad.py

El script no modifica los datos originales. Genera un resumen local en
data/processed/calidad_recalls_2018_2025.json para dejar los controles
reproducibles y detecta problemas que deben detener el análisis.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ENTRADA = ROOT / "data" / "processed" / "recalls_2018_2025.csv"
SALIDA = ROOT / "data" / "processed" / "calidad_recalls_2018_2025.json"
COLUMNAS_REQUERIDAS = {
    "categoria",
    "product_code",
    "res_event_number",
    "product_res_number",
    "event_date_initiated",
    "event_date_terminated",
    "recall_status",
    "root_cause_description",
}


def es_fecha_valida(valor: str) -> bool:
    """Devuelve si una fecha no vacía usa el formato ISO esperado."""
    try:
        date.fromisoformat(valor)
    except ValueError:
        return False
    return True


def contar_vacios(filas: list[dict[str, str]], columna: str) -> int:
    return sum(not fila[columna].strip() for fila in filas)


def validar() -> dict[str, object]:
    """Lee la tabla y devuelve métricas de calidad sin alterar registros."""
    with ENTRADA.open(encoding="utf-8", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames is None:
            raise ValueError("La tabla de recalls no tiene encabezados.")
        faltantes = COLUMNAS_REQUERIDAS.difference(lector.fieldnames)
        if faltantes:
            raise ValueError(f"Faltan columnas requeridas: {', '.join(sorted(faltantes))}")
        filas = list(lector)

    if not filas:
        raise ValueError("La tabla de recalls está vacía.")

    product_ids = [fila["product_res_number"].strip() for fila in filas]
    event_ids = [fila["res_event_number"].strip() for fila in filas]
    product_repetidos = sum(cantidad > 1 for cantidad in Counter(product_ids).values() if cantidad)
    event_repetidos = sum(cantidad > 1 for cantidad in Counter(event_ids).values() if cantidad)
    fechas_inicio_invalidas = sum(
        not es_fecha_valida(fila["event_date_initiated"]) for fila in filas
    )
    fechas_cierre_no_vacias = [
        fila["event_date_terminated"] for fila in filas if fila["event_date_terminated"].strip()
    ]
    fechas_cierre_invalidas = sum(not es_fecha_valida(fecha) for fecha in fechas_cierre_no_vacias)

    resultado = {
        "archivo": ENTRADA.name,
        "filas": len(filas),
        "regla_unidad_analisis": "product_res_number: un registro por recall de producto",
        "product_res_number_unicos": len(set(product_ids)),
        "product_res_number_vacios": sum(not valor for valor in product_ids),
        "grupos_product_res_number_repetidos": product_repetidos,
        "res_event_number_unicos": len(set(event_ids)),
        "grupos_res_event_number_repetidos": event_repetidos,
        "fechas_inicio_vacias": contar_vacios(filas, "event_date_initiated"),
        "fechas_inicio_invalidas": fechas_inicio_invalidas,
        "fechas_cierre_vacias": contar_vacios(filas, "event_date_terminated"),
        "fechas_cierre_invalidas": fechas_cierre_invalidas,
        "causa_raiz_vacia": contar_vacios(filas, "root_cause_description"),
    }
    if resultado["product_res_number_vacios"] or resultado["grupos_product_res_number_repetidos"]:
        raise ValueError("La clave de unidad de análisis no es única o tiene valores vacíos.")
    if resultado["fechas_inicio_vacias"] or resultado["fechas_inicio_invalidas"]:
        raise ValueError("Hay fechas de inicio faltantes o inválidas.")
    return resultado


def main() -> None:
    resumen = validar()
    SALIDA.write_text(json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(resumen, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
