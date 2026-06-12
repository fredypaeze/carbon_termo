from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon_principal.csv"
output_file = BASE_DIR / "outputs" / "tables" / "resumen_catalogo_carbon.xlsx"

df = pd.read_csv(input_file)

resumen_agente = (
    df.groupby("agente", as_index=False)
    .agg(
        recursos=("recurso_xm", "count"),
        capacidad_mw=("capacidad_mw", "sum")
    )
    .sort_values("capacidad_mw", ascending=False)
)

resumen_departamento = (
    df.groupby("departamento", as_index=False)
    .agg(
        recursos=("recurso_xm", "count"),
        capacidad_mw=("capacidad_mw", "sum")
    )
    .sort_values("capacidad_mw", ascending=False)
)

with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="catalogo_principal", index=False)
    resumen_agente.to_excel(writer, sheet_name="resumen_agente", index=False)
    resumen_departamento.to_excel(writer, sheet_name="resumen_departamento", index=False)

print("Resumen generado correctamente.")
print(f"Archivo: {output_file}")
print("\nResumen por agente:")
print(resumen_agente)
print("\nResumen por departamento:")
print(resumen_departamento)
