# Backlog analítico - Proyecto carbón térmico

## Objetivo

Registrar temas pendientes del análisis para priorizarlos y desarrollarlos progresivamente sin perder trazabilidad.

---

## 1. Catálogo de plantas térmicas a carbón

- [x] Identificar recursos XM que usan carbón.
- [x] Separar recursos principales y secundarios.
- [x] Calcular capacidad efectiva neta total.
- [ ] Validar PPA4 y razón de ausencia en generación/consumo.
- [ ] Validar si todos los recursos principales siguen operativos.

---

## 2. Generación eléctrica
- [x] Descargar generación horaria desde XM.
- [x] Normalizar generación horaria y diaria.
- [x] Calcular factor de uso diario.
- [ ] Ampliar periodo histórico.
- [ ] Construir serie mensual y anual.
- [ ] Identificar generación en escenarios de alta/baja hidrología.

---

## 3. Consumo de combustible

- [x] Descargar consumo de combustible en MBTU desde XM.
- [x] Normalizar consumo horario y diario.
- [x] Calcular MBTU/MWh.
- [ ] Separar claramente consumo por tipo de combustible.
- [ ] Validar valores atípicos de eficiencia.
- [ ] Convertir MBTU a toneladas de carbón.

---

## 4. Calidad del carbón

- [ ] Identificar poder calorífico por planta o proveedor.
- [ ] Identificar humedad.
- [ ] Identificar cenizas.
- [ ] Identificar azufre.
- [ ] Definir rangos técnicos aceptables por planta.
- [ ] Documentar fuente de calidad del carbón.

---

## 5. Inventarios físicos de carbón

- [ ] Identificar si existe reporte de inventario por planta.
- [ ] Obtener inventario actual en toneladas.
- [ ] Obtener inventario mínimo operativo.
- [ ] Obtener inventario máximo de almacenamiento.
- [ ] Calcular días de autonomía.
- [ ] Definir semáforo de riesgo por autonomía.

---

## 6. Precios y costos del carbón

- [ ] Identificar precio del carbón en origen.
- [ ] Identificar precio del carbón puesto en planta.
- [ ] Estimar diferencia entre precio en mina y costo en planta.
- [ ] Separar costo del carbón y costo logístico.
- [ ] Asociar costo de combustible al costo de producción por planta.
- [ ] Calcular costo estimado por MWh generado.
- [ ] Comparar costo combustible vs precio de oferta/despacho XM.
- [ ] Evaluar variación de costos en escenarios normal, desfavorable y crítico.

---

## 7. Logística de abastecimiento

- [ ] Identificar proveedor o zona minera de origen por planta.
- [ ] Identificar ruta de transporte.
- [ ] Estimar distancia mina-planta.
- [ ] Identificar restricciones viales, férreas o portuarias.
- [ ] Estimar tiempo de reposición.
- [ ] Evaluar riesgo logístico.

---

## 8. Escenarios

- [ ] Definir escenario favorable.
- [ ] Definir escenario base.
- [ ] Definir escenario desfavorable.
- [ ] Definir escenario crítico.
- [ ] Estimar generación esperada por escenario.
- [ ] Estimar consumo de carbón por escenario.
- [ ] Estimar costos por escenario.
- [ ] Estimar días de autonomía por escenario.

---

## 9. Modelo / simulador

- [ ] Construir panel histórico generación-consumo.
- [ ] Integrar inventarios.
- [ ] Integrar poder calorífico.
- [ ] Integrar costos.
- [ ] Calcular riesgo por planta.
- [ ] Construir simulador de autonomía.
- [ ] Evaluar si hay datos suficientes para predictor.

---

## 10. Entregables

- [x] Catálogo inicial de plantas a carbón.
- [x] Panel generación-consumo de prueba.
- [ ] Informe técnico de fuentes y brechas.
- [ ] Matriz de datos faltantes para reunión.
- [ ] Simulador inicial de escenarios.
- [ ] Tablero de seguimiento.