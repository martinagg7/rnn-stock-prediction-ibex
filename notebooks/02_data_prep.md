##  Variables Temporales

| **Variable** | **Tipo** | **Descripción** | **Utilidad** |
|---------------|-----------|------------------|---------------|
| `sin_dayofweek`, `cos_dayofweek` | Cíclicas | Representan el patrón semanal (efectos lunes–viernes) | Captan estacionalidad semanal |
| `is_start_month` | Binaria | Marca el inicio de mes bursátil | Detectar efectos de flujo de capital/inicio de mes |
| `is_end_month` | Binaria | Marca el fin de mes bursátil | Identificar efectos de cierre contable o reequilibrio |

---

##  Variables Técnicas 

| **Variable** | **Tipo** | **Fórmula / Descripción** | **Utilidad** |
|---------------|-----------|-----------------------------|---------------|
| `return_1d` | Continua | $(Close_t - Close_{t-1}) / Close_{t-1}$ | Cambio porcentual diario (dirección inmediata) |
| `return_3d` | Continua | $(Close_t - Close_{t-3}) / Close_{t-3}$ | Tendencia a corto plazo (3 días) |
| `ma_5` | Continua | Promedio móvil de 5 cierres | Indica la dirección general y suaviza ruido |
| `volatility_5d` | Continua | Desviación estándar de retornos en 5 días | Mide el riesgo o nerviosismo reciente |
| `momentum_5d` | Continua | $Close_t - Close_{t-5}$ | Fuerza y velocidad del movimiento |
| `dist_to_ma5` | Continua | $Close_t - MA_5$ | Detecta sobrecompra o sobreventa respecto a la media |

---

##  Variables Exógenas (mercado general y contexto internacional)

| **Variable** | **Tipo** | **Descripción** | **Utilidad** |
|---------------|-----------|------------------|---------------|
| `return_1d_ibex` | Continua | Retorno diario del IBEX 35 | Mide correlación con el mercado español |
| `return_1d_sp500` | Continua | Retorno diario del S&P 500 | Captura efectos globales o de contagio financiero |
| `return_1d_mexico` | Continua | Retorno diario del IPC (México) – relevante para BBVA | Refleja exposición internacional de BBVA (~45%) |
| `return_1d_brasil` | Continua | Retorno diario del Bovespa (Brasil) – relevante para Santander | Refleja exposición internacional de Santander (~25%) |

---

## Variables Fundamentales (eventos corporativos)

| **Variable** | **Tipo** | **Descripción** | **Interpretación / Efecto esperado** |
|---------------|-----------|------------------|--------------------------------------|
| `is_dividend` | Binaria (0/1) | Día *ex-dividend*, cuando la acción cotiza sin derecho a dividendo | Puede provocar caídas automáticas por ajuste contable |
| `div_amount` | Numérica (€) | Importe del dividendo pagado por acción | Representa la remuneración al accionista |
