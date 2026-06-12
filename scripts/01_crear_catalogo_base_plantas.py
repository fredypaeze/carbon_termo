from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
INTERIM_DIR = BASE_DIR / "data" / "interim"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

RAW_DIR.mkdir(parents=True, exist_ok=True)
INTERIM_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

URL_XM = "https://sinergox.xm.com.co/Histricos/Listado_Recursos_Generacion.xlsx"

raw_file = RAW_DIR / "Listado_Recursos_Generacion_XM.xlsx"
interim_file = INTERIM_DIR / "catalogo_recursos_xm_completo.xlsx"
processed_file = PROCESSED_DIR / "catalogo_plantas_carbon.csv"
validation_file = INTERIM_DIR / "catalogo_plantas_carbon_validacion.xlsx"

print("Descargando listado de recursos de generación XM...")
df = pd.read_excel(URL_XM, header=None)

df.to_excel(raw_file, index=False, header=False)

# Detectar fila de encabezados
header_row = df[df.apply(
    lambda row: row.astype(str).str.contains("Nombre Recurso", case=False, na=False).any(),
    axis=1
)].index[0]

df = pd.read_excel(URL_XM, header=header_row)
df.columns = [str(c).strip() for c in df.columns]

df.to_excel(interim_file, index=False)

print("Columnas detectadas:")
print(df.columns.tolist())

# Filtro preliminar: recursos asociados a carbón
cols_texto = df.astype(str).apply(lambda col: col.str.upper())

mask_carbon = cols_texto.apply(
    lambda row: row.str.contains("CARBON|CARBÓN", regex=True, na=False).any(),
    axis=1
)

carbon = df[mask_carbon].copy()

# Crear catálogo homologado
catalogo = pd.DataFrame()
catalogo["id_planta"] = range(1, len(carbon) + 1)
catalogo["recurso_xm"] = carbon.get("Nombre Recurso", "")
catalogo["nombre_planta"] = carbon.get("Nombre Recurso", "")
catalogo["agente"] = carbon.get("Agente", "")
catalogo["departamento"] = ""
catalogo["municipio"] = ""
catalogo["latitud"] = ""
catalogo["longitud"] = ""
catalogo["combustible_principal"] = "CARBÓN"
catalogo["combustible_secundario"] = ""
catalogo["capacidad_mw"] = carbon.get("Capacidad Efectiva Neta [MW]", "")
catalogo["estado_operacion"] = ""
catalogo["tipo_despacho"] = carbon.get("Tipo Despacho", "")
catalogo["tecnologia"] = ""
catalogo["fuente"] = URL_XM
catalogo["fecha_actualizacion"] = pd.Timestamp.today().date()
catalogo["observaciones"] = "Filtro preliminar por coincidencia textual con carbón/carbon."

catalogo.to_csv(processed_file, index=False, encoding="utf-8-sig")
catalogo.to_excel(validation_file, index=False)

print("\nCatálogo preliminar de plantas a carbón creado:")
print(f"- {processed_file}")
print(f"- {validation_file}")
print(f"\nRegistros encontrados: {len(catalogo)}")