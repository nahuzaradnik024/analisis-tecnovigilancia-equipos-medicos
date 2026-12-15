"""Extrae el recorte definido de openFDA de forma reproducible.

Recalls: descarga registros individuales por codigo de producto.
Eventos: descarga solamente conteos agregados por anio/tipo y problema.

Uso:
    python src/extraer_openfda.py
    python src/extraer_openfda.py --modo recalls
    python src/extraer_openfda.py --modo eventos
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen


BASE_URL = "https://api.fda.gov"
ROOT = Path(__file__).resolve().parents[1]
CODIGOS_PATH = ROOT / "data" / "codigos_producto.csv"
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
DESDE = 2018
HASTA = 2025
LIMITE = 1_000


def consultar(endpoint: str, parametros: dict[str, str | int]) -> dict:
    """Consulta un endpoint de openFDA y devuelve su JSON."""
    # Centralizo la consulta para mantener el mismo timeout y formato.
    url = f"{BASE_URL}{endpoint}?{urlencode(parametros)}"
    with urlopen(url, timeout=60) as respuesta:
        return json.load(respuesta)


def cargar_codigos() -> list[dict[str, str]]:
    with CODIGOS_PATH.open(encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


def rango_fecha(campo: str, anio_inicio: int = DESDE, anio_fin: int = HASTA) -> str:
    return f"{campo}:[{anio_inicio}0101 TO {anio_fin}1231]"


def obtener_recalls(codigo: str) -> list[dict]:
    """Pagina todos los recalls de un codigo dentro del periodo definido."""
    busqueda = f"product_code:{codigo} AND {rango_fecha('event_date_initiated')}"
    registros: list[dict] = []
    skip = 0

    # Uso paginación porque la API limita la cantidad de filas por respuesta.
    while True:
        respuesta = consultar(
            "/device/recall.json",
            {"search": busqueda, "limit": LIMITE, "skip": skip},
        )
        lote = respuesta.get("results", [])
        registros.extend(lote)
        total = respuesta["meta"]["results"]["total"]
        if len(registros) >= total:
            return registros
        skip += LIMITE


def valor_openfda(registro: dict, campo: str) -> str:
    valor = registro.get("openfda", {}).get(campo, "")
    if isinstance(valor, list):
        return " | ".join(str(item) for item in valor if item)
    return str(valor or "")


def extraer_recalls(codigos: list[dict[str, str]]) -> dict[str, int]:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    raw_path = RAW_DIR / f"recalls_{DESDE}_{HASTA}.jsonl"
    csv_path = PROCESSED_DIR / f"recalls_{DESDE}_{HASTA}.csv"
    campos = [
        "categoria",
        "product_code",
        "res_event_number",
        "product_res_number",
        "event_date_initiated",
        "event_date_terminated",
        "recall_status",
        "root_cause_description",
        "reason_for_recall",
        "product_description",
        "recalling_firm",
        "product_quantity",
        "device_name_fda",
        "device_class_fda",
        "medical_specialty_fda",
    ]
    resumen: dict[str, int] = {}

    # Conservo JSONL crudo y CSV analítico en paralelo.
    with raw_path.open("w", encoding="utf-8") as raw, csv_path.open(
        "w", encoding="utf-8", newline=""
    ) as salida:
        writer = csv.DictWriter(salida, fieldnames=campos)
        writer.writeheader()

        for definicion in codigos:
            codigo = definicion["product_code"]
            registros = obtener_recalls(codigo)
            resumen[codigo] = len(registros)
            for registro in registros:
                raw.write(
                    json.dumps(
                        {"categoria": definicion["categoria"], "product_code": codigo, "registro": registro},
                        ensure_ascii=False,
                    )
                    + "\n"
                )
                writer.writerow(
                    {
                        "categoria": definicion["categoria"],
                        "product_code": codigo,
                        "res_event_number": registro.get("res_event_number", ""),
                        "product_res_number": registro.get("product_res_number", ""),
                        "event_date_initiated": registro.get("event_date_initiated", ""),
                        "event_date_terminated": registro.get("event_date_terminated", ""),
                        "recall_status": registro.get("recall_status", ""),
                        "root_cause_description": registro.get("root_cause_description", ""),
                        "reason_for_recall": registro.get("reason_for_recall", ""),
                        "product_description": registro.get("product_description", ""),
                        "recalling_firm": registro.get("recalling_firm", ""),
                        "product_quantity": registro.get("product_quantity", ""),
                        "device_name_fda": valor_openfda(registro, "device_name"),
                        "device_class_fda": valor_openfda(registro, "device_class"),
                        "medical_specialty_fda": valor_openfda(
                            registro, "medical_specialty_description"
                        ),
                    }
                )

    return resumen


def contar_eventos(codigo: str, anio: int, campo: str) -> list[dict[str, str | int]]:
    busqueda = (
        f"device.device_report_product_code:{codigo} AND "
        f"{rango_fecha('date_received', anio, anio)}"
    )
    respuesta = consultar("/device/event.json", {"search": busqueda, "count": campo})
    return respuesta.get("results", [])


def extraer_eventos_agregados(codigos: list[dict[str, str]]) -> tuple[int, int]:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    sufijo = f"_{codigos[0]['product_code'].lower()}" if len(codigos) == 1 else ""
    tipos_path = PROCESSED_DIR / f"eventos_por_anio_tipo_{DESDE}_{HASTA}{sufijo}.csv"
    indicadores_path = PROCESSED_DIR / f"indicador_problema_producto_{DESDE}_{HASTA}{sufijo}.csv"
    filas_tipo = 0
    filas_problema = 0

    # Para eventos uso conteos agregados: no descargo millones de reportes.
    with tipos_path.open("w", encoding="utf-8", newline="") as tipos, indicadores_path.open(
        "w", encoding="utf-8", newline=""
        ) as indicadores:
        writer_tipos = csv.DictWriter(
            tipos, fieldnames=["categoria", "product_code", "anio", "event_type", "cantidad_reportes"]
        )
        writer_indicadores = csv.DictWriter(
            indicadores,
            fieldnames=["categoria", "product_code", "product_problem_flag", "cantidad_reportes"],
        )
        writer_tipos.writeheader()
        writer_indicadores.writeheader()

        for definicion in codigos:
            codigo = definicion["product_code"]
            for anio in range(DESDE, HASTA + 1):
                for fila in contar_eventos(codigo, anio, "event_type.exact"):
                    writer_tipos.writerow(
                        {
                            "categoria": definicion["categoria"],
                            "product_code": codigo,
                            "anio": anio,
                            "event_type": fila["term"],
                            "cantidad_reportes": fila["count"],
                        }
                    )
                    filas_tipo += 1
                print(f"Eventos agregados: {codigo}, {anio}", flush=True)

            indicadores_periodo = consultar(
                "/device/event.json",
                {
                    "search": (
                        f"device.device_report_product_code:{codigo} AND "
                        f"{rango_fecha('date_received')}"
                    ),
                    "count": "product_problem_flag.exact",
                },
            )
            for fila in indicadores_periodo.get("results", []):
                writer_indicadores.writerow(
                    {
                        "categoria": definicion["categoria"],
                        "product_code": codigo,
                        "product_problem_flag": fila["term"],
                        "cantidad_reportes": fila["count"],
                    }
                )
                filas_problema += 1
            print(f"Indicador de problema: {codigo}", flush=True)

    return filas_tipo, filas_problema


def consolidar_eventos(codigos: list[dict[str, str]]) -> tuple[int, int]:
    """Une las salidas por código sin realizar nuevas consultas a la API."""
    # Combino las salidas por código sin volver a consultar la API.
    destinos = {
        "tipos": PROCESSED_DIR / f"eventos_por_anio_tipo_{DESDE}_{HASTA}.csv",
        "indicadores": PROCESSED_DIR / f"indicador_problema_producto_{DESDE}_{HASTA}.csv",
    }
    configuracion = {
        "tipos": ["categoria", "product_code", "anio", "event_type", "cantidad_reportes"],
        "indicadores": ["categoria", "product_code", "product_problem_flag", "cantidad_reportes"],
    }
    filas: dict[str, int] = {"tipos": 0, "indicadores": 0}

    for nombre, campos in configuracion.items():
        with destinos[nombre].open("w", encoding="utf-8", newline="") as destino:
            writer = csv.DictWriter(destino, fieldnames=campos)
            writer.writeheader()
            for definicion in codigos:
                codigo = definicion["product_code"].lower()
                origen = PROCESSED_DIR / f"{'eventos_por_anio_tipo' if nombre == 'tipos' else 'indicador_problema_producto'}_{DESDE}_{HASTA}_{codigo}.csv"
                if not origen.exists():
                    raise FileNotFoundError(f"Falta la salida de eventos para {codigo.upper()}: {origen.name}")
                with origen.open(encoding="utf-8", newline="") as archivo:
                    for fila in csv.DictReader(archivo):
                        writer.writerow(fila)
                        filas[nombre] += 1

    return filas["tipos"], filas["indicadores"]


def contar_recalls_extraidos() -> dict[str, int]:
    ruta = PROCESSED_DIR / f"recalls_{DESDE}_{HASTA}.csv"
    resumen: dict[str, int] = {}
    with ruta.open(encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            codigo = fila["product_code"]
            resumen[codigo] = resumen.get(codigo, 0) + 1
    return resumen


def guardar_metadatos(resumen_recalls: dict[str, int], filas_tipo: int, filas_problema: int) -> None:
    metadatos = {
        "fecha_extraccion_utc": datetime.now(timezone.utc).isoformat(),
        "periodo": {"desde": DESDE, "hasta": HASTA},
        "fuente": "openFDA",
        "recalls_por_codigo": resumen_recalls,
        "filas_eventos_por_anio_tipo": filas_tipo,
        "filas_indicador_problema_producto": filas_problema,
        "nota": "Los eventos se consultaron como conteos agregados; no se descargaron eventos crudos.",
    }
    ruta = PROCESSED_DIR / "metadatos_extraccion.json"
    ruta.write_text(json.dumps(metadatos, indent=2, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--modo",
        choices=["todo", "recalls", "eventos", "combinar-eventos"],
        default="todo",
    )
    parser.add_argument("--codigo", help="Ejecuta eventos para un único código, por ejemplo FRN.")
    argumentos = parser.parse_args()
    codigos = cargar_codigos()
    if argumentos.codigo:
        codigos = [fila for fila in codigos if fila["product_code"] == argumentos.codigo.upper()]
        if not codigos:
            parser.error("El código indicado no está en data/codigos_producto.csv")
        if argumentos.modo != "eventos":
            parser.error("--codigo solo se utiliza con --modo eventos")
    resumen_recalls: dict[str, int] = {}
    filas_tipo = 0
    filas_problema = 0

    if argumentos.modo in {"todo", "recalls"}:
        resumen_recalls = extraer_recalls(codigos)
        print(f"Recalls descargados: {sum(resumen_recalls.values())}")
    if argumentos.modo in {"todo", "eventos"}:
        filas_tipo, filas_problema = extraer_eventos_agregados(codigos)
        print(f"Filas agregadas por tipo de evento: {filas_tipo}")
        print(f"Filas agregadas de problemas de producto: {filas_problema}")

    if argumentos.modo == "todo":
        guardar_metadatos(resumen_recalls, filas_tipo, filas_problema)
        print("Metadatos guardados en data/processed/metadatos_extraccion.json")
    if argumentos.modo == "combinar-eventos":
        codigos = cargar_codigos()
        filas_tipo, filas_problema = consolidar_eventos(codigos)
        guardar_metadatos(contar_recalls_extraidos(), filas_tipo, filas_problema)
        print(f"Filas consolidadas por tipo de evento: {filas_tipo}")
        print(f"Filas consolidadas del indicador de problema: {filas_problema}")
        print("Metadatos guardados en data/processed/metadatos_extraccion.json")


if __name__ == "__main__":
    main()
