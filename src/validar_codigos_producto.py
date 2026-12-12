"""Mide el volumen del recorte propuesto antes de descargar los datos completos."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen


BASE_URL = "https://api.fda.gov"
ROOT = Path(__file__).resolve().parents[1]
CODIGOS = ROOT / "data" / "codigos_producto.csv"
INICIO = "20180101"
FIN = "20251231"


def total(endpoint: str, search: str) -> int:
    parametros = urlencode({"search": search, "limit": 1})
    with urlopen(f"{BASE_URL}{endpoint}?{parametros}", timeout=30) as respuesta:
        datos = json.load(respuesta)
    return datos["meta"]["results"]["total"]


def main() -> None:
    with CODIGOS.open(encoding="utf-8", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            codigo = fila["product_code"]
            recalls = total(
                "/device/recall.json",
                f"product_code:{codigo} AND event_date_initiated:[{INICIO} TO {FIN}]",
            )
            eventos = total(
                "/device/event.json",
                f"device.device_report_product_code:{codigo} AND date_received:[{INICIO} TO {FIN}]",
            )
            print(f"{codigo}\t{fila['categoria']}\t{recalls}\t{eventos}")


if __name__ == "__main__":
    main()
