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
