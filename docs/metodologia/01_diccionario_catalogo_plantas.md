# Diccionario - Catálogo maestro de plantas térmicas a carbón

## Objetivo

Identificar y caracterizar las plantas termoeléctricas que usan carbón térmico en Colombia, para servir como tabla base del análisis de generación, consumo, inventarios, costos, logística y escenarios de autonomía.

## Unidad de análisis

Planta termoeléctrica / recurso de generación.

## Tabla objetivo

Nombre: `catalogo_plantas_carbon`

## Campos

| Campo | Descripción | Tipo | Prioridad |
|---|---|---:|---:|
| id_planta | Identificador interno homologado | texto | Alta |
| recurso_xm | Código o nombre del recurso en XM | texto | Alta |
| nombre_planta | Nombre oficial de la planta | texto | Alta |
| agente | Agente generador responsable | texto | Alta |
| departamento | Departamento de ubicación | texto | Alta |
| municipio | Municipio de ubicación | texto | Alta |
| latitud | Coordenada geográfica | decimal | Media |
| longitud | Coordenada geográfica | decimal | Media |
| combustible_principal | Combustible principal declarado | texto | Alta |
| combustible_secundario | Combustible alterno o de respaldo | texto | Media |
| capacidad_mw | Capacidad efectiva neta en MW | decimal | Alta |
| estado_operacion | Activa, retirada, pruebas, mantenimiento, etc. | texto | Alta |
| tipo_despacho | Centralmente despachada / no despachada | texto | Media |
| tecnologia | Tecnología de generación | texto | Media |
| fuente | Fuente oficial del dato | texto | Alta |
| fecha_actualizacion | Fecha de consulta o actualización | fecha | Alta |
| observaciones | Notas de validación o inconsistencias | texto | Media |

## Fuentes esperadas

- XM / Sinergox
- UPME
- MinEnergía
- Generadores
- ANDEG
- Informes técnicos sectoriales

## Uso analítico

Esta tabla permitirá cruzar:

- generación histórica;
- consumo de carbón;
- inventarios físicos;
- costos;
- restricciones logísticas;
- calidad del carbón;
- escenarios de autonomía.

## Regla metodológica

Sin catálogo validado de plantas no se construyen escenarios ni indicadores de autonomía.