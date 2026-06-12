from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon.csv"

principal_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon_principal.csv"
secundario_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon_secundario.csv"

df = pd.read_csv(input_file)

for col in ["estado_operacion", "tipo_despacho", "tipo_generacion", "clasificacion"]:
    df[col] = df[col].astype(str).str.upper().str.strip()

principal = df[
    (df["estado_operacion"] == "OPERACIÓN") &
    (df["tipo_despacho"] == "DC") &
    (df["tipo_generacion"] == "TERMICA") &
    (df["clasificacion"] == "NORMAL")
].copy()

secundario = df.drop(principal.index).copy()

principal.to_csv(principal_file, index=False, encoding="utf-8-sig")
secundario.to_csv(secundario_file, index=False, encoding="utf-8-sig")

print("Clasificación completada.")
print(f"Principal: {len(principal)} registros")
print(f"Secundario: {len(secundario)} registros")
print(f"Capacidad principal MW: {principal['capacidad_mw'].sum():,.1f}")
print(f"Capacidad secundaria MW: {secundario['capacidad_mw'].sum():,.1f}")