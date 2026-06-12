from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]

input_file = BASE_DIR / "data" / "interim" / "catalogo_recursos_xm_completo.xlsx"
output_file = BASE_DIR / "data" / "processed" / "catalogo_plantas_carbon.csv"
validation_file = BASE_DIR / "data" / "interim" / "catalogo_plantas_carbon_validacion.xlsx"

df = pd.read_excel(input_file)

# Normalizar texto
df["Combustible por Defecto"] = df["Combustible por Defecto"].astype(str).str.upper().str.strip()

# Filtrar recursos que usan carbón
carbon = df[df["Combustible por Defecto"].str.contains("CARBON|CARBÓN", regex=True, na=False)].copy()

catalogo = pd.DataFrame({
    "id_planta": range(1, len(carbon) + 1),
    "codigo_sic": carbon["Código SIC"],
    "recurso_xm": carbon["Nombre Recurso"],
    "nombre_planta": carbon["Nombre Recurso"],
    "agente": carbon["Agente Representante"],
    "departamento": carbon["Departamento"],
    "municipio": carbon["Municipio"],
    "latitud": "",
    "longitud": "",
    "combustible_principal": carbon["Combustible por Defecto"],
    "combustible_secundario": "",
    "capacidad_mw": carbon["Capacidad Efectiva Neta [MW]"],
    "estado_operacion": carbon["Estado Recurso"],
    "tipo_despacho": carbon["Tipo Despacho"],
    "tipo_generacion": carbon["Tipo Generación"],
    "clasificacion": carbon["Clasificación"],
    "tecnologia": "",
    "fuente": "XM - Listado Recursos Generación",
    "fecha_actualizacion": pd.Timestamp.today().date(),
    "observaciones": "Filtro por combustible por defecto igual a carbón."
})

catalogo.to_csv(output_file, index=False, encoding="utf-8-sig")
catalogo.to_excel(validation_file, index=False)

print("Catálogo de plantas/recurso carbón creado.")
print(f"Registros encontrados: {len(catalogo)}")
print(f"CSV: {output_file}")
print(f"Excel validación: {validation_file}")