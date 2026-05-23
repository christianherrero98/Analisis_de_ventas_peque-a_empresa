import pandas as pd
import matplotlib.pyplot as plt
import os

# CARGA DE DATOS
# Leemos el dataset desde la carpeta /datos del repositorio
# Nota: el dataset contiene id, fecha y monto de ventas
# El análisis se centra en evolución temporal de ventas

df = pd.read_csv('datos/sales_sample_2024.csv')

print("=== DATASET CARGADO CORRECTAMENTE ===")
print(f"Total de registros: {len(df)}")
print("\nPrimeras filas del dataset:")
print(df.head())

# -------------------------------------------------------------
# PREPARACIÓN DE DATOS
# Convertimos fecha a datetime para agrupar por mes
# -------------------------------------------------------------
df['sales_date'] = pd.to_datetime(df['sales_date'])
df['mes'] = df['sales_date'].dt.to_period('M')

# -------------------------------------------------------------
# INDICADOR 1 - VENTAS TOTALES
# Suma de todos los montos del período analizado
# Responde al requerimiento: VENTAS-19
# -------------------------------------------------------------
ventas_totales = df['sales_amount'].sum()
print(f"\n=== VENTAS TOTALES DEL PERÍODO ===")
print(f"${ventas_totales:,.2f}")

# -------------------------------------------------------------
# INDICADOR 2 - DÍA CON MAYOR VOLUMEN DE VENTAS
# Identifica el mejor día de ventas del período
# Responde al requerimiento: VENTAS-20
# -------------------------------------------------------------
idx_max = df['sales_amount'].idxmax()
dia_max = df.loc[idx_max, 'sales_date'].strftime('%d/%m/%Y')
monto_max = df.loc[idx_max, 'sales_amount']
print(f"\n=== DÍA CON MAYOR VOLUMEN DE VENTAS ===")
print(f"Fecha: {dia_max}")
print(f"Monto: ${monto_max:,.2f}")

# -------------------------------------------------------------
# INDICADOR 3 - MES CON MEJORES VENTAS
# Agrupa por mes y determina cuál tuvo mayor facturación
# Responde al requerimiento: VENTAS-21
# -------------------------------------------------------------
ventas_por_mes = df.groupby('mes')['sales_amount'].sum()
mes_mejor = ventas_por_mes.idxmax()
monto_mes = ventas_por_mes.max()
print(f"\n=== MES CON MEJORES VENTAS ===")
print(f"Mes: {mes_mejor}")
print(f"Total: ${monto_mes:,.2f}")
print(f"\n=== VENTAS POR MES ===")
print(ventas_por_mes)
