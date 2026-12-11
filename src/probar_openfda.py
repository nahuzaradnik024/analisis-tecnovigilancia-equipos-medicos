"""Prueba mínima de las fuentes openFDA usadas en el proyecto.

No descarga el conjunto completo. Guarda tres registros de cada endpoint para
inspeccionar la estructura real de los campos antes de diseñar la extracción.

Uso:
    python src/probar_openfda.py
"""

from __future__ import annotations

import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


BASE_URL = "https://api.fda.gov"
ENDPOINTS = {
    "recalls": "/device/recall.json?limit=3",
    "enforcement": "/device/enforcement.json?limit=3",
    "eventos": "/device/event.json?limit=3",
}
PRUEBAS_DE_FILTRO = {
    "recall_por_codigo": "/device/recall.json?search=product_code:MGQ&limit=1",
    "recall_por_fecha": (
        "/device/recall.json?search=event_date_initiated:[20180101+TO+20251231]&limit=1"
    ),
    "evento_por_codigo": "/device/event.json?search=device.device_report_product_code:FNJ&limit=1",
    "evento_por_fecha": "/device/event.json?search=date_received:[20180101+TO+20251231]&limit=1",
}
ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"


def descargar_json(url: str) -> dict:
    """Descarga una respuesta JSON y muestra un error entendible si falla."""
    try:
        with urlopen(url, timeout=30) as respuesta:
            return json.load(respuesta)
    except HTTPError as error:
        raise RuntimeError(f"La API devolvió HTTP {error.code} para {url}") from error
    except URLError as error:
        raise RuntimeError(f"No se pudo conectar con openFDA: {error.reason}") from error


def claves(diccionario: dict) -> str:
    return ", ".join(sorted(diccionario))


def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    for nombre, ruta in ENDPOINTS.items():
        datos = descargar_json(f"{BASE_URL}{ruta}")
        destino = RAW_DIR / f"prueba_{nombre}.json"
        destino.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")

        resultados = datos.get("results", [])
        print(f"\n{nombre.upper()}")
        print(f"Registros descargados: {len(resultados)}")
        print(f"Total informado por la API: {datos.get('meta', {}).get('results', {}).get('total')}")
        if not resultados:
            continue

        primero = resultados[0]
        print(f"Campos del primer registro: {claves(primero)}")

        if nombre == "eventos":
            dispositivos = primero.get("device", [])
            print(f"Dispositivos en el primer evento: {len(dispositivos)}")
            if dispositivos and isinstance(dispositivos[0], dict):
                print(f"Campos del primer dispositivo: {claves(dispositivos[0])}")

        print(f"Muestra cruda guardada en: {destino.relative_to(ROOT)}")

    print("\nPRUEBAS DE FILTRO")
    for nombre, ruta in PRUEBAS_DE_FILTRO.items():
        datos = descargar_json(f"{BASE_URL}{ruta}")
        destino = RAW_DIR / f"prueba_{nombre}.json"
        destino.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
        total = datos.get("meta", {}).get("results", {}).get("total")
        print(f"{nombre}: {total} coincidencia(s); muestra en {destino.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
