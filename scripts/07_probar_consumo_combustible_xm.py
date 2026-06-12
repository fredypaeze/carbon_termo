from pathlib import Path
import json
import requests
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

catalogo_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon_principal.csv"
raw_json_file = BASE_DIR / "data" / "raw" / "xm_consumo_combustible_carbon_test.json"
output_file = BASE_DIR / "data" / "interim" / "xm_consumo_combustible_carbon_test.xlsx"

df_cat = pd.read_csv(catalogo_file)
codigos = df_cat["codigo_sic"].dropna().astype(str).unique().tolist()

url = "https://servapibi.xm.com.co/hourly"

payload = {
    "MetricId": "ConsCombustibleMBTU",
    "StartDate": "2026-06-01",
    "EndDate": "2026-06-07",
    "Entity": "Recurso",
    "Filter": codigos
}

print("Consultando consumo de combustible XM...")
print(f"Recursos consultados: {len(codigos)}")

response = requests.post(url, json=payload, timeout=60)
print(f"Status code: {response.status_code}")
print("Respuesta XM:")
print(response.text[:1000])

response.raise_for_status()

data = response.json()

with open(raw_json_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

if isinstance(data, dict):
    if "Items" in data:
        df = pd.json_normalize(data["Items"])
    elif "data" in data:
        df = pd.json_normalize(data["data"])
    else:
        df = pd.json_normalize(data)
elif isinstance(data, list):
    df = pd.json_normalize(data)
else:
    raise ValueError("Formato de respuesta no reconocido.")

df.to_excel(output_file, index=False)

print("Consulta completada.")
print(f"JSON: {raw_json_file}")
print(f"Excel: {output_file}")
print("Columnas detectadas:")
print(df.columns.tolist())
print(df.head())
