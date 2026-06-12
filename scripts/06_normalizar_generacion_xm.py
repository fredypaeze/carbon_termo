from pathlib import Path
import ast
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data" / "interim" / "xm_generacion_carbon_test.xlsx"
catalogo_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon_principal.csv"

output_horario = BASE_DIR / "data" / "processed" / "generacion_carbon_horaria_test.csv"
output_diario = BASE_DIR / "data" / "processed" / "generacion_carbon_diaria_test.csv"
control_file = BASE_DIR / "outputs" / "tables" / "control_generacion_carbon_test.xlsx"

df = pd.read_excel(input_file)
catalogo = pd.read_csv(catalogo_file)

registros = []

for _, row in df.iterrows():
    fecha = row["Date"]
    entidades = ast.literal_eval(row["HourlyEntities"])

    for entidad in entidades:
        valores = entidad["Values"]
        codigo = valores.get("code")

        for h in range(1, 25):
            col_hora = f"Hour{h:02d}"
            valor = valores.get(col_hora)

            if valor in ["", None]:
                valor = 0

            registros.append({
                "fecha": fecha,
                "hora": h,
                "codigo_sic": codigo,
                "generacion_kwh": float(valor),
                "generacion_mwh": float(valor) / 1000
            })

horario = pd.DataFrame(registros)

# Agregar datos del catálogo
horario = horario.merge(
    catalogo[["codigo_sic", "recurso_xm", "nombre_planta", "agente", "departamento", "municipio", "capacidad_mw"]],
    on="codigo_sic",
    how="left"
)

diario = (
    horario.groupby(
        ["fecha", "codigo_sic", "recurso_xm", "nombre_planta", "agente", "departamento", "municipio", "capacidad_mw"],
        as_index=False
    )
    .agg(
        generacion_kwh=("generacion_kwh", "sum"),
        generacion_mwh=("generacion_mwh", "sum"),
        horas_con_generacion=("generacion_kwh", lambda x: (x > 0).sum())
    )
)

diario["factor_uso_diario"] = diario["generacion_mwh"] / (diario["capacidad_mw"] * 24)

# Control de recursos
recursos_catalogo = set(catalogo["codigo_sic"].astype(str))
recursos_generacion = set(horario["codigo_sic"].astype(str))

faltantes = sorted(recursos_catalogo - recursos_generacion)

resumen = (
    diario.groupby(["codigo_sic", "recurso_xm"], as_index=False)
    .agg(
        dias_con_dato=("fecha", "nunique"),
        generacion_mwh_total=("generacion_mwh", "sum"),
        horas_con_generacion=("horas_con_generacion", "sum"),
        factor_uso_promedio=("factor_uso_diario", "mean")
    )
    .sort_values("generacion_mwh_total", ascending=False)
)

horario.to_csv(output_horario, index=False, encoding="utf-8-sig")
diario.to_csv(output_diario, index=False, encoding="utf-8-sig")

with pd.ExcelWriter(control_file, engine="openpyxl") as writer:
    diario.to_excel(writer, sheet_name="generacion_diaria", index=False)
    resumen.to_excel(writer, sheet_name="resumen_recurso", index=False)
    pd.DataFrame({"codigo_sic_faltante": faltantes}).to_excel(writer, sheet_name="faltantes", index=False)

print("Normalización completada.")
print(f"Horario: {output_horario}")
print(f"Diario: {output_diario}")
print(f"Control: {control_file}")
print(f"Recursos en catálogo: {len(recursos_catalogo)}")
print(f"Recursos con generación: {len(recursos_generacion)}")
print(f"Faltantes: {faltantes}")