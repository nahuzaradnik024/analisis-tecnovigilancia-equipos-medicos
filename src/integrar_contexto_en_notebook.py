"""Agrega al notebook la sección hospitalaria ya preparada para Tableau."""

import json
from pathlib import Path


RAIZ = Path(__file__).resolve().parents[1]
RUTA = RAIZ / "notebooks" / "01_recalls_inicial.ipynb"


def celda(tipo, texto):
    return {"cell_type": tipo, "metadata": {}, "source": texto.splitlines(True), **({"outputs": [], "execution_count": None} if tipo == "code" else {})}


def main():
    with RUTA.open(encoding="utf-8") as archivo:
        notebook = json.load(archivo)
    marcador = "## 6. Contexto hospitalario de EE.UU. y comparación descriptiva con PBA"
    if any(marcador in "".join(c.get("source", [])) for c in notebook["cells"]):
        print("La sección ya estaba integrada.")
        return

    nuevas = [
        celda("markdown", f"""{marcador}

Esta sección agrega contexto hospitalario al análisis de la FDA. No vincula un dispositivo con un hospital ni prueba causalidad: la fuente HHS no informa qué equipo se usó, cuántas unidades estaban instaladas ni cuántas horas funcionaron.

Para evitar problemas de cobertura, en la comparación anual uso los meses desde el 15/07/2020 con al menos 45 jurisdicciones reportando. PBA se presenta como referencia descriptiva: sus días-cama disponibles y la ocupación calculada no son idénticos a las camas reportadas por HHS.
"""),
        celda("code", """# Cargo las tablas contextuales que también quedan listas para Tableau.
RUTA_HOSPITALES = ROOT / 'reports' / 'tables' / 'anexos_contexto' / 'hospitales_eeuu_mensual.csv'
RUTA_COMPARACION = ROOT / 'reports' / 'tables' / 'anexos_contexto' / 'comparacion_fda_pba_eeuu.csv'
hospitales = pd.read_csv(RUTA_HOSPITALES, parse_dates=['fecha_inicio'])
comparacion = pd.read_csv(RUTA_COMPARACION)
hospitales.head()
"""),
        celda("code", """# Evolución mensual de ocupación y camas reportadas en EE.UU.
hospitales_grafico = hospitales[hospitales['fecha_inicio'] >= '2020-07-15'].copy()
figura, ejes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
ejes[0].plot(hospitales_grafico['fecha_inicio'], hospitales_grafico['ocupacion_internacion_promedio'], label='Ocupación de internación')
ejes[0].plot(hospitales_grafico['fecha_inicio'], hospitales_grafico['ocupacion_uci_adulta_promedio'], label='Ocupación de UCI adulta')
ejes[0].set_ylabel('Porcentaje')
ejes[0].set_title('Ocupación hospitalaria mensual en EE.UU.')
ejes[0].legend()
ejes[1].plot(hospitales_grafico['fecha_inicio'], hospitales_grafico['camas_internacion_promedio'] / 1000, label='Camas de internación')
ejes[1].plot(hospitales_grafico['fecha_inicio'], hospitales_grafico['camas_covid_usadas_promedio'] / 1000, label='Camas ocupadas por COVID')
ejes[1].set_ylabel('Miles de camas')
ejes[1].set_xlabel('Mes')
ejes[1].legend()
for eje in ejes:
    eje.grid(alpha=.25)
plt.tight_layout()
plt.show()
"""),
        celda("code", """# Comparo ocupación EE.UU. y PBA sin tratarlas como métricas equivalentes.
figura, eje = plt.subplots(figsize=(10, 5))
eje.plot(comparacion['anio'], comparacion['ocupacion_internacion_eeuu'], marker='o', label='EE.UU. · internación')
eje.plot(comparacion['anio'], comparacion['ocupacion_pba'], marker='o', label='PBA · ocupación calculada')
eje.set_title('Ocupación hospitalaria: EE.UU. y PBA')
eje.set_xlabel('Año')
eje.set_ylabel('Porcentaje')
eje.legend()
eje.grid(alpha=.25)
plt.show()
"""),
        celda("code", """# Muestro la tabla anual que relaciona contexto hospitalario y tecnovigilancia.
comparacion[['anio', 'ocupacion_internacion_eeuu', 'camas_internacion_eeuu',
             'camas_covid_eeuu', 'recalls_ventiladores', 'eventos_ventiladores',
             'recalls_total', 'eventos_total', 'ocupacion_pba']]
"""),
        celda("markdown", """### Lectura de esta sección

En 2020 la ocupación promedio de internación fue cercana al 69% en EE.UU. y 67,83% en PBA. En 2021 subió a casi 74% en EE.UU. y 69,37% en PBA. Yo uso esta coincidencia temporal para contextualizar los registros de ventiladores y bombas, no para afirmar que la ocupación haya causado los recalls o los reportes MAUDE.

Las bombas de infusión son especialmente relevantes porque su función clínica está relacionada con la administración continua de medicamentos y soluciones. Sin embargo, el volumen de reportes también puede depender de la cantidad de equipos instalados, las reglas de notificación o cambios administrativos. Por eso lo presento como una señal para investigar y no como una tasa real de fallas.
"""),
    ]
    notebook["cells"].extend(nuevas)
    with RUTA.open("w", encoding="utf-8", newline="\n") as archivo:
        json.dump(notebook, archivo, ensure_ascii=False, indent=1)
        archivo.write("\n")
    print(f"Se agregaron {len(nuevas)} celdas a {RUTA}")


if __name__ == "__main__":
    main()
