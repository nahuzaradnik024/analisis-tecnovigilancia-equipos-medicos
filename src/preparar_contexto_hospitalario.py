"""Descarga y prepara el contexto hospitalario de EE.UU. para Tableau.

La fuente original es HHS/HealthData.gov. Como su endpoint histórico fue
retirado, la descarga se realiza desde la API de Delphi, que documenta una
copia del mismo conjunto HHS y conserva la fecha de corte 2024-05-03.
"""

from __future__ import annotations

import json
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import pandas as pd


RAIZ = Path(__file__).resolve().parents[1]
TABLAS_FDA = RAIZ / "reports" / "tables"
REPORTES = TABLAS_FDA / "anexos_contexto"
PROCESADOS = RAIZ / "data" / "processed" / "anexos_contexto"

ESTADOS = "AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY PR VI".split()
INICIO = "20200101"
FIN = "20240503"
BASE = "https://api.delphi.cmu.edu/epidata/covid_hosp_state_timeseries/"


def descargar_estado(estado: str) -> list[dict]:
    """Descarga un estado completo y devuelve solo campos analíticos."""
    params = urllib.parse.urlencode({"states": estado, "dates": f"{INICIO}-{FIN}"})
    with urllib.request.urlopen(f"{BASE}?{params}", timeout=180) as respuesta:
        contenido = json.load(respuesta)
    if contenido.get("result") != 1:
        raise RuntimeError(f"{estado}: {contenido.get('message')}")
    campos = {
        "state", "date", "issue", "inpatient_beds", "inpatient_beds_used",
        "inpatient_beds_used_covid", "inpatient_beds_utilization",
        "inpatient_beds_utilization_numerator", "inpatient_beds_utilization_denominator",
        "inpatient_bed_covid_utilization", "total_staffed_adult_icu_beds",
        "adult_icu_bed_utilization", "adult_icu_bed_utilization_numerator",
        "adult_icu_bed_utilization_denominator", "total_adult_patients_hosp_confirmed_covid",
    }
    return [{k: fila.get(k) for k in campos} for fila in contenido["epidata"]]


def descargar_todo() -> pd.DataFrame:
    filas: list[dict] = []
    with ThreadPoolExecutor(max_workers=6) as ejecutor:
        tareas = {ejecutor.submit(descargar_estado, estado): estado for estado in ESTADOS}
        for tarea in as_completed(tareas):
            filas.extend(tarea.result())
    datos = pd.DataFrame(filas)
    datos["fecha"] = pd.to_datetime(datos["date"].astype(str), format="%Y%m%d")
    datos["anio"] = datos["fecha"].dt.year
    datos["mes"] = datos["fecha"].dt.to_period("M").astype(str)
    return datos.sort_values(["fecha", "state"]).reset_index(drop=True)


def resumir_eeuu(datos: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Construye indicadores nacionales diarios y mensuales con ponderación."""
    numeradores = pd.to_numeric(datos["inpatient_beds_utilization_numerator"], errors="coerce")
    denominadores = pd.to_numeric(datos["inpatient_beds_utilization_denominator"], errors="coerce")
    datos = datos.assign(_num=numeradores, _den=denominadores)
    diario = datos.groupby("fecha", as_index=False).agg(
        estados_reportados=("state", "nunique"),
        camas_internacion=("inpatient_beds", "sum"),
        camas_internacion_usadas=("inpatient_beds_used", "sum"),
        camas_covid_usadas=("inpatient_beds_used_covid", "sum"),
        pacientes_covid_internados=("total_adult_patients_hosp_confirmed_covid", "sum"),
        numerador_ocupacion=("_num", "sum"),
        denominador_ocupacion=("_den", "sum"),
        numerador_uci=("adult_icu_bed_utilization_numerator", "sum"),
        denominador_uci=("adult_icu_bed_utilization_denominator", "sum"),
    )
    diario["ocupacion_internacion"] = diario["numerador_ocupacion"] / diario["denominador_ocupacion"] * 100
    diario["ocupacion_uci_adulta"] = diario["numerador_uci"] / diario["denominador_uci"] * 100
    diario["anio"] = diario["fecha"].dt.year
    diario["mes"] = diario["fecha"].dt.to_period("M").astype(str)
    diario = diario.drop(columns=["numerador_ocupacion", "denominador_ocupacion", "numerador_uci", "denominador_uci"])
    mensual = diario.groupby("mes", as_index=False).agg(
        fecha_inicio=("fecha", "min"), fecha_fin=("fecha", "max"),
        dias_observados=("fecha", "nunique"), estados_reportados_promedio=("estados_reportados", "mean"),
        camas_internacion_promedio=("camas_internacion", "mean"), camas_internacion_usadas_promedio=("camas_internacion_usadas", "mean"),
        camas_covid_usadas_promedio=("camas_covid_usadas", "mean"), pacientes_covid_internados_promedio=("pacientes_covid_internados", "mean"),
        ocupacion_internacion_promedio=("ocupacion_internacion", "mean"), ocupacion_uci_adulta_promedio=("ocupacion_uci_adulta", "mean"),
    )
    mensual["anio"] = pd.to_datetime(mensual["fecha_inicio"]).dt.year
    return diario, mensual


def preparar_tabla_comparacion(mensual: pd.DataFrame) -> pd.DataFrame:
    """Une HHS con FDA y PBA como comparación descriptiva, no causal."""
    fda_recalls = pd.read_csv(TABLAS_FDA / "01_recalls_por_categoria_anio.csv")
    fda_eventos = pd.read_csv(TABLAS_FDA / "03_eventos_por_categoria_anio_tipo.csv")
    recalls = fda_recalls.groupby("anio", as_index=False).agg(recalls_total=("recalls", "sum"), recalls_ventiladores=("recalls", lambda s: int(s[fda_recalls.loc[s.index, "product_code"].eq("CBK")].sum())))
    eventos = fda_eventos.groupby("anio", as_index=False).agg(eventos_total=("cantidad_reportes", "sum"), eventos_ventiladores=("cantidad_reportes", lambda s: int(s[fda_eventos.loc[s.index, "product_code"].eq("CBK")].sum())))
    # Antes del 15/07/2020 la cobertura estatal es incompleta. Para comparar
    # años, usamos únicamente meses con al menos 45 jurisdicciones reportando.
    mensual_comparable = mensual[
        mensual["fecha_inicio"].ge("2020-07-15")
        & mensual["estados_reportados_promedio"].ge(45)
        & mensual["anio"].between(2020, 2024)
    ]
    eeuu = mensual_comparable.groupby("anio", as_index=False).agg(
        ocupacion_internacion_eeuu=("ocupacion_internacion_promedio", "mean"), ocupacion_uci_eeuu=("ocupacion_uci_adulta_promedio", "mean"),
        camas_internacion_eeuu=("camas_internacion_promedio", "mean"), camas_covid_eeuu=("camas_covid_usadas_promedio", "mean"),
        pacientes_covid_eeuu=("pacientes_covid_internados_promedio", "mean"),
    )
    pba = pd.read_csv(RAIZ / "data" / "external" / "anexos_contexto" / "pba_rendimiento_anual.csv")
    pba = pba[["anio", "dias_camas_disponible", "pacientes_dias", "ocupacion_calculada"]].rename(columns={"dias_camas_disponible": "dias_cama_disponibles_pba", "pacientes_dias": "pacientes_dia_pba", "ocupacion_calculada": "ocupacion_pba"})
    tabla = eeuu.merge(recalls, on="anio", how="left").merge(eventos, on="anio", how="left").merge(pba, on="anio", how="left")
    tabla["periodo_comparable"] = "2020-2024; EE.UU. desde 15/07/2020 y con >=45 jurisdicciones reportando"
    tabla["tipo_comparacion"] = "Contexto descriptivo internacional; no es una relación causal ni una equivalencia de cobertura"
    return tabla.sort_values("anio")


def preparar_correlaciones(tabla: pd.DataFrame) -> pd.DataFrame:
    """Calcula asociaciones exploratorias y deja explícito el n pequeño."""
    pares = {
        "recalls_totales_vs_ocupacion_eeuu": ("recalls_total", "ocupacion_internacion_eeuu"),
        "recalls_ventiladores_vs_ocupacion_eeuu": ("recalls_ventiladores", "ocupacion_internacion_eeuu"),
        "eventos_ventiladores_vs_ocupacion_eeuu": ("eventos_ventiladores", "ocupacion_internacion_eeuu"),
        "ocupacion_pba_vs_ocupacion_eeuu": ("ocupacion_pba", "ocupacion_internacion_eeuu"),
    }
    filas = []
    for nombre, (x, y) in pares.items():
        muestra = tabla[[x, y]].dropna()
        filas.append({
            "comparacion": nombre,
            "n_anios": len(muestra),
            "correlacion_pearson": muestra[x].corr(muestra[y], method="pearson"),
            # Se calcula sobre rangos para no exigir scipy como dependencia.
            "correlacion_spearman": muestra[x].rank().corr(muestra[y].rank()),
            "lectura": "Exploratoria: n=5 años, no permite afirmar causalidad ni generalizar",
        })
    return pd.DataFrame(filas)


def main() -> None:
    PROCESADOS.mkdir(parents=True, exist_ok=True)
    REPORTES.mkdir(parents=True, exist_ok=True)
    datos = descargar_todo()
    diario, mensual = resumir_eeuu(datos)
    diario.to_csv(PROCESADOS / "hhs_hospitales_eeuu_diario.csv", index=False)
    mensual.to_csv(REPORTES / "hospitales_eeuu_mensual.csv", index=False)
    comparacion = preparar_tabla_comparacion(mensual)
    comparacion.to_csv(REPORTES / "comparacion_fda_pba_eeuu.csv", index=False)
    preparar_correlaciones(comparacion).to_csv(REPORTES / "correlaciones_exploratorias.csv", index=False)
    print(f"Filas estatales: {len(datos):,}; días nacionales: {len(diario):,}; meses: {len(mensual):,}")


if __name__ == "__main__":
    main()
