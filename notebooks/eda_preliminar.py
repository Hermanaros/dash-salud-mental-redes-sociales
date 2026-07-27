import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Configuración visual
sns.set_theme(style="whitegrid")

# %% [1] CARGA DE DATOS
# ---------------------------------------------------------
# Busca el archivo CSV en la carpeta data
data_folder = "data"
archivos_csv = [f for f in os.listdir(data_folder) if f.endswith('.csv')]

if not archivos_csv:
    print("⚠️ No se encontraron archivos CSV en la carpeta 'data'.")
else:
    file_path = os.path.join(data_folder, archivos_csv[0])
    df = pd.read_csv(file_path)
    print(f"✅ Dataset cargado con éxito: {archivos_csv[0]}")
    print(f"Filas: {df.shape[0]} | Columnas: {df.shape[1]}")
    print("\nNombres exactos de las columnas:")
    print(df.columns.tolist())

# %% [2] EXPLORACIÓN DE EDADES
# ---------------------------------------------------------
col_edad = 'Age' if 'Age' in df.columns else df.columns[df.columns.str.lower() == 'age'].tolist()[0]

print("\n--- RESUMEN DE EDADES ---")
print(df[col_edad].describe())

# Gráfico rápido de distribución de edades
plt.figure(figsize=(8, 4))
sns.histplot(df[col_edad], bins=10, kde=True, color='purple')
plt.title("Distribución de Edades")
plt.show()

# %% [3] EXPLORACIÓN DE PLATAFORMAS Y GÉNERO
# ---------------------------------------------------------
# Buscar automáticamente columnas categóricas (texto)
cols_categoricas = df.select_dtypes(include=['object']).columns.tolist()
print("\n--- VARIABLES CATEGÓRICAS DETECTADAS ---")
print(cols_categoricas)

# Muestra el conteo exacto de cada variable categórica
for col in cols_categoricas:
    print(f"\nDistribución en la columna: {col}")
    print(df[col].value_counts(dropna=False))
    print("-" * 30)