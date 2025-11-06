##  Estructura del DataFrame final

**Registros:** 4044  
**Periodo:** 2010-01-11 → 2025-10-31  
**Columnas totales:** 23  



###  Variables originales del activo

| Variable | Rango esperado | Descripción |
|-----------|----------------|--------------|
| `Open` | ≈ [1, 20] | Precio de apertura diario. |
| `High` | ≈ [1, 20] | Precio máximo alcanzado durante la sesión. |
| `Low` | ≈ [1, 20] | Precio mínimo alcanzado durante la sesión. |
| `Close` | ≈ [1, 20] | Precio de cierre de la jornada. |
| `Adj Close` | ≈ [1, 20] | Precio ajustado tras dividendos y splits. |
| `Volume` | ≈ [10⁶, 10⁸] | Volumen negociado de acciones. |
| `Dividends` | [0, ~0.6] | Importe de dividendos pagados (si los hay). |
| `Stock Splits` | {0, 1/n} | Indica divisiones o agrupaciones de acciones. |


###  Variables temporales (calendario)

| Variable | Rango esperado | Descripción |
|-----------|----------------|--------------|
| `sin_dayofweek` | [-1, 1] | Componente senoidal del día de la semana (codificación cíclica). |
| `cos_dayofweek` | [-1, 1] | Componente cosenoidal del día de la semana. |
| `is_start_month` | {0, 1} | Indica si el día corresponde al inicio de mes. |
| `is_end_month` | {0, 1} | Indica si el día corresponde al final de mes. |



###  Variables técnicas (endógenas del banco)

| Variable | Rango esperado | Descripción |
|-----------|----------------|--------------|
| `return_1d` | [-0.05, 0.05] | Retorno porcentual diario. |
| `return_3d` | [-0.10, 0.10] | Retorno porcentual acumulado a tres días. |
| `ma_5` | ≈ [1, 20] | Media móvil simple de los últimos 5 cierres. |
| `volatility_5d` | [0, 0.05] | Desviación típica de los retornos en 5 días. |
| `momentum_5d` | [-1, 1] | Diferencia absoluta entre el precio actual y el de hace 5 días. |
| `dist_to_ma5` | [-0.05, 0.05] | Distancia relativa al valor de la media móvil de 5 días. |
| `close_lag1` | ≈ [1, 20] | Precio de cierre del día anterior. |
| `close_lag2` | ≈ [1, 20] | Precio de cierre de hace dos días. |



###  Variables exógenas (IBEX 35)

| Variable | Rango esperado | Descripción |
|-----------|----------------|--------------|
| `ibex_return_1d` | [-0.03, 0.03] | Retorno porcentual diario del IBEX 35. |
| `ibex_momentum_5d` | [-500, 500] | Diferencia absoluta del valor del IBEX respecto a hace 5 días. |
| `ibex_volatility_5d` | [0, 0.02] | Volatilidad de los retornos del IBEX en los últimos 5 días. |



###  Resumen de categorías

| Categoría | Nº de variables | Ejemplos |
|------------|----------------|-----------|
| Originales | 8 | `Open`, `Close`, `Volume`, `Dividends` |
| Temporales | 4 | `sin_dayofweek`, `is_end_month` |
| Técnicas (endógenas) | 8 | `return_1d`, `ma_5`, `momentum_5d` |
| Exógenas (IBEX) | 3 | `ibex_return_1d`, `ibex_volatility_5d` |

