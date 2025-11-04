# EDA — Predicción de Acciones (BBVA / Santander)

---

## FASE 1 — Preparación inicial
**Objetivo:** asegurar que los datos estén limpios, coherentes y en formato temporal correcto.

| Paso | Qué haces | Objetivo | Estado |
|------|------------|-----------|---------|
| 1 | Cargar CSVs (`bbva_history.csv`, `santander_history.csv`). | Ver columnas, tipos y rango temporal. | X |
| 2 | Convertir `Date` a `datetime64[ns]` sin zona horaria. | Permitir filtrado y agrupación correcta. | X |
| 3 | Ordenar por fecha y eliminar duplicados. | Asegurar integridad temporal. | X |

---

## FASE 2 — Análisis descriptivo de precios y retornos
**Objetivo:** entender la dinámica diaria y la volatilidad de cada banco.

| Paso | Qué haces | Qué detectas | Estado |
|------|------------|---------------|---------|
| 4 | Visualización de precios diarios (2010–2025). | Identificar tendencias o periodos de cambio. | X |
| 5 | Cálculo de retornos simples y logarítmicos. | Ver crecimiento relativo y volatilidad. | X |
| 6 | Estadísticas básicas de retornos (`describe()`). | Determinar rentabilidad y volatilidad. | X |
| 7 | Gráfico de retornos (2020–2025). | Identificar máximos, mínimos y eventos extremos. | X |

---

## FASE 3 — Medias móviles y suavizado
**Objetivo:** estudiar la tendencia y posibles patrones estacionales.

| Paso | Qué haces | Qué aporta | Estado |
|------|------------|------------|---------|
| 8 | Calcular medias móviles (SMA20, SMA60, EMA12M). | Detectar tendencias locales y globales. | Pendiente |
| 9 | Media mensual y media móvil de 12 meses. | Ver estacionalidad y tendencias largas. | Pendiente |
| 10 | Interpretación conjunta BBVA/Santander. | Identificar diferencias estructurales. | Pendiente |
| 10+ | Descomposición temporal (STL). | Separar tendencia, estacionalidad y residuo. | Pendiente |

---

## FASE 4 — Análisis estructural y de régimen
**Objetivo:** definir desde qué año entrenar y comprobar estabilidad.

| Paso | Qué haces | Qué aporta | Estado |
|------|------------|------------|---------|
| 11 | Comparar volatilidad pre/post 2020. | Detectar cambio de régimen. | X |
| 12 | Correlación anual con 2025. | Ver qué años son más parecidos al actual. | X |
| 13 | Distribución de retornos (histogramas). | Ver si cambió la estructura. | x |
| 14 | Test ADF (estacionariedad). | Ver si se necesita diferenciar la serie. | Pendiente |

---

## FASE 5 — Dependencia temporal
**Objetivo:** decidir cuántos días mirar hacia atrás (lags).

| Paso | Qué haces | Qué aporta | Estado |
|------|------------|------------|---------|
| 15 | ACF/PACF de retornos. | Identificar memoria temporal. | Pendiente |
| 16 | Selección de ventana (30, 60, 90 días). | Definir input de la RNN. | Pendiente |

---

## FASE 6 — Variables temporales y macroeconómicas
**Objetivo:** enriquecer el modelo con contexto externo.

| Paso | Tipo | Ejemplo | Por qué ayuda | Estado |
|------|------|----------|----------------|---------|
| 17 | Calendario | Día, mes, fin de mes, trimestre. | Captar patrones repetitivos. | Pendiente |
| 18 | Festivos y eventos especiales | Semana Santa, Navidad. | Reflejar efectos de calendario. | Pendiente |
| 19 | Variables macro | EURIBOR, IPC, PIB, BCE, IBEX35, SP500. | Añadir contexto económico. | Pendiente |
| 20 | Volatilidad implícita | Índice VIX. | Medir riesgo del mercado. | Pendiente |

---
