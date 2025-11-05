import yfinance as yf
import pandas as pd
from datetime import datetime
import os

# Configuración
simbolos = {
    'IBEX_35': '^IBEX',
    'SP500': '^GSPC'
}
fecha_inicio = '2010-01-01'
fecha_fin = datetime.now().strftime('%Y-%m-%d')

# Crear carpeta si no existe
carpeta = 'data/raw'
os.makedirs(carpeta, exist_ok=True)

# Descarga y guarda
for nombre, simbolo in simbolos.items():
    print(f"Descargando {nombre}...")
    datos = yf.download(simbolo, start=fecha_inicio, end=fecha_fin, progress=False)
    
    if datos.empty:
        print(f"Error en {nombre}.")
        continue
    
    # Nombres simplificados
    archivo = os.path.join(carpeta, 'ibex.csv' if 'IBEX' in nombre else 'sp500.csv')
    datos.to_csv(archivo)  # Esto guarda limpio: sin fila extra de Ticker
    
    print(f"Guardado: {archivo}")
    print(f"Registros: {len(datos)} (desde {datos.index[0].date()} hasta {datos.index[-1].date()})")
    print("Cabecera del CSV (limpia):\n", datos.head(1).to_csv(index=True))  # Preview de la primera fila + cabecera
    print("-" * 60)

print("CSV guardado en carpeta data/raw.")