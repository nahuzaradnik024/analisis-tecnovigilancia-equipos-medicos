"""Genera figuras en español para la presentación final."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


RAIZ = Path(__file__).resolve().parents[1]
TABLAS_FDA = RAIZ / "reports" / "tables"
TABLAS_CONTEXTO = TABLAS_FDA / "anexos_contexto"
FIGURAS = RAIZ / "reports" / "figures"
FIGURAS_CONTEXTO = FIGURAS / "anexos_contexto"
FIGURAS.mkdir(parents=True, exist_ok=True)
FIGURAS_CONTEXTO.mkdir(parents=True, exist_ok=True)
COLORES = {
    "FRN": "#0072B2", "CBK": "#D55E00", "MKJ": "#009E73", "MHX": "#CC79A7"
}
NOMBRES = {"FRN": "Bombas de infusión", "CBK": "Ventiladores", "MKJ": "Desfibriladores", "MHX": "Monitores"}


def guardar(figura, nombre, directorio=FIGURAS):
    figura.tight_layout()
    figura.savefig(directorio / nombre, dpi=180, bbox_inches="tight")
    plt.close(figura)


def grafico_recalls_eventos():
    datos = pd.read_csv(TABLAS_FDA / "01_recalls_por_categoria_anio.csv")
    figura, ejes = plt.subplots(2, 1, figsize=(11, 8), sharex=True)
    for codigo, grupo in datos.groupby("product_code"):
        ejes[0].plot(grupo.anio, grupo.recalls, marker="o", label=NOMBRES[codigo], color=COLORES[codigo])
        ejes[1].plot(grupo.anio, grupo.eventos_regulatorios, marker="o", label=NOMBRES[codigo], color=COLORES[codigo])
    ejes[0].set_title("Recalls y eventos regulatorios registrados por la FDA")
    ejes[0].set_ylabel("Cantidad de recalls")
    ejes[1].set_ylabel("Eventos regulatorios")
    ejes[1].set_xlabel("Año")
    ejes[0].legend(ncol=2)
    for eje in ejes:
        eje.grid(alpha=.25)
    guardar(figura, "presentacion_01_recalls_eventos.png")


def grafico_maude():
    datos = pd.read_csv(TABLAS_FDA / "06_resumen_por_categoria.csv").sort_values("reportes_eventos")
    figura, eje = plt.subplots(figsize=(10, 5.5))
    barras = eje.barh(datos.categoria, datos.reportes_eventos, color=[COLORES[c] for c in datos.product_code])
    eje.set_xscale("log")
    eje.set_xlabel("Reportes de eventos adversos (escala logarítmica)")
    eje.set_title("Reportes MAUDE acumulados por categoría (2018–2025)")
    for barra, valor in zip(barras, datos.reportes_eventos):
        eje.text(valor * 1.08, barra.get_y() + barra.get_height() / 2, f"{valor:,.0f}".replace(",", "."), va="center", fontsize=9)
    eje.grid(axis="x", alpha=.25)
    guardar(figura, "presentacion_02_reportes_maude.png")


def grafico_hospitales():
    datos = pd.read_csv(TABLAS_CONTEXTO / "hospitales_eeuu_mensual.csv", parse_dates=["fecha_inicio"])
    # Desde julio de 2020 la cobertura es comparable entre jurisdicciones.
    datos = datos[datos.fecha_inicio.ge("2020-07-15")].copy()
    figura, ejes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    ejes[0].plot(datos.fecha_inicio, datos.ocupacion_internacion_promedio, color="#0072B2", label="Ocupación de internación")
    ejes[0].plot(datos.fecha_inicio, datos.ocupacion_uci_adulta_promedio, color="#D55E00", label="Ocupación de UCI adulta")
    ejes[0].axvspan(pd.Timestamp("2020-07-15"), pd.Timestamp("2022-12-31"), color="#F0E442", alpha=.22, label="Contexto COVID")
    ejes[0].set_ylabel("Porcentaje")
    ejes[0].set_title("Capacidad y ocupación hospitalaria en EE.UU.")
    ejes[0].legend()
    ejes[1].plot(datos.fecha_inicio, datos.camas_internacion_promedio / 1000, color="#009E73", label="Camas de internación")
    ejes[1].plot(datos.fecha_inicio, datos.camas_covid_usadas_promedio / 1000, color="#CC79A7", label="Camas ocupadas por COVID")
    ejes[1].set_ylabel("Miles de camas")
    ejes[1].set_xlabel("Mes")
    ejes[1].legend()
    for eje in ejes:
        eje.grid(alpha=.25)
    guardar(figura, "hospitales_eeuu.png", FIGURAS_CONTEXTO)


def grafico_comparacion_pba():
    datos = pd.read_csv(TABLAS_CONTEXTO / "comparacion_fda_pba_eeuu.csv")
    figura, eje = plt.subplots(figsize=(10, 5.5))
    eje.plot(datos.anio, datos.ocupacion_internacion_eeuu, marker="o", linewidth=2.5, label="EE.UU. · internación", color="#0072B2")
    eje.plot(datos.anio, datos.ocupacion_pba, marker="o", linewidth=2.5, label="PBA · ocupación calculada", color="#D55E00")
    eje.set_title("Ocupación hospitalaria: EE.UU. y PBA")
    eje.set_xlabel("Año")
    eje.set_ylabel("Porcentaje")
    eje.set_ylim(60, 80)
    eje.grid(alpha=.25)
    eje.legend()
    guardar(figura, "comparacion_eeuu_pba.png", FIGURAS_CONTEXTO)


def grafico_dispositivos():
    comparacion = pd.read_csv(TABLAS_CONTEXTO / "comparacion_fda_pba_eeuu.csv")
    hospital = comparacion[["anio", "ocupacion_internacion_eeuu"]].copy()
    recalls = pd.read_csv(TABLAS_FDA / "01_recalls_por_categoria_anio.csv")
    eventos = pd.read_csv(TABLAS_FDA / "03_eventos_por_categoria_anio_tipo.csv").groupby(["anio", "product_code"], as_index=False)["cantidad_reportes"].sum()
    figura, ejes = plt.subplots(1, 2, figsize=(13, 5.5), sharey=True)
    for eje, codigo, titulo in zip(ejes, ["CBK", "FRN"], ["Ventiladores", "Bombas de infusión"]):
        base = hospital.merge(recalls[recalls.product_code.eq(codigo)][["anio", "recalls"]], on="anio").merge(eventos[eventos.product_code.eq(codigo)], on="anio")
        base = base[base.anio.between(2020, 2024)].copy()
        for columna, etiqueta, color in [("ocupacion_internacion_eeuu", "Ocupación EE.UU.", "#0072B2"), ("recalls", "Recalls FDA", COLORES[codigo]), ("cantidad_reportes", "Reportes MAUDE", "#666666")]:
            valores = base[columna] / base.loc[base.anio.eq(2020), columna].iloc[0] * 100
            eje.plot(base.anio, valores, marker="o", label=etiqueta, color=color)
        eje.set_title(f"{titulo}: evolución indexada")
        eje.set_xlabel("Año")
        eje.grid(alpha=.25)
    ejes[0].set_ylabel("Índice (2020 = 100)")
    ejes[1].legend(fontsize=8)
    figura.suptitle("Contexto hospitalario y tecnovigilancia — lectura exploratoria", y=1.02)
    guardar(figura, "dispositivos_contexto.png", FIGURAS_CONTEXTO)


if __name__ == "__main__":
    plt.rcParams["font.family"] = "DejaVu Sans"
    grafico_recalls_eventos()
    grafico_maude()
    grafico_hospitales()
    grafico_comparacion_pba()
    grafico_dispositivos()
    print("Figuras generadas en reports/figures")
