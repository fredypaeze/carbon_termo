from pathlib import Path
import pandas as pd
import numpy as np

BASE_DIR = Path(__file__).resolve().parents[1]

gen_file = BASE_DIR / "data" / "processed" / "generacion_carbon_diaria_test.csv"
cons_file = BASE_DIR / "data" / "processed" / "consumo_combustible_carbon_diario_test.csv"

output_file = BASE_DIR / "data" / "processed" / "panel_generacion_consumo_carbon_test.csv"
control_file = BASE_DIR / "outputs" / "tables" / "control_generacion_consumo_carbon_test.xlsx"

gen = pd.read_csv(gen_file)
cons = pd.read_csv(cons_file)

panel = gen.merge(
    cons[["fecha", "codigo_sic", "consumo_mbtu", "horas_con_consumo"]],
    on=["fecha", "codigo_sic"],
    how="outer"
)

panel["generacion_mwh"] = panel["generacion_mwh"].fillna(0)
panel["consumo_mbtu"] = panel["consumo_mbtu"].fillna(0)

panel["mbtu_por_mwh"] = np.where(
    panel["generacion_mwh"] > 0,
    panel["consumo_mbtu"] / panel["generacion_mwh"],
    np.nan
)

panel["generacion_mwh_dia_max"] = panel["capacidad_mw"] * 24
panel["factor_uso_diario"] = np.where(
    panel["generacion_mwh_dia_max"] > 0,
    panel["generacion_mwh"] / panel["generacion_mwh_dia_max"],
    np.nan
)

resumen = (
    panel.groupby(["codigo_sic", "recurso_xm"], as_index=False)
    .agg(
        dias=("fecha", "nunique"),
        generacion_mwh_total=("generacion_mwh", "sum"),
        consumo_mbtu_total=("consumo_mbtu", "sum"),
        mbtu_por_mwh_promedio=("mbtu_por_mwh", "mean"),
        factor_uso_promedio=("factor_uso_diario", "mean")
    )
    .sort_values("generacion_mwh_total", ascending=False)
)

panel.to_csv(output_file, index=False, encoding="utf-8-sig")

with pd.ExcelWriter(control_file, engine="openpyxl") as writer:
    panel.to_excel(writer, sheet_name="panel_diario", index=False)
    resumen.to_excel(writer, sheet_name="resumen_recurso", index=False)

print("Panel generación-consumo construido.")
print(f"Panel: {output_file}")
print(f"Control: {control_file}")
print(resumen)