# %% [1] LIBRERÍAS Y CONFIGURACIÓN DE RUTA
# =========================================================
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# TRUCO PARA EVITAR EL ERROR DE RUTA: 
# Si ejecutamos esto desde la carpeta "notebooks", subimos un nivel al directorio raíz.
if os.path.basename(os.getcwd()) == 'notebooks':
    os.chdir('..')

# Cargamos los datos
ruta_archivo = "data/Teen_Mental_Health_Dataset.csv"
df = pd.read_csv(ruta_archivo)

print(f"✅ Datos cargados correctamente. Dimensión: {df.shape}")

# %% [2] MATRIZ DE CORRELACIÓN (Buscando la historia)
# =========================================================
# Equivalente en R: cor(df) y corrplot()

# 1. Filtramos solo las columnas numéricas (no podemos correlacionar texto)
df_numerico = df.select_dtypes(include=['float64', 'int64'])

# 2. Calculamos la matriz de correlación (Método Pearson)
correlaciones = df_numerico.corr()

# 3. Dibujamos un Mapa de Calor (Heatmap)
plt.figure(figsize=(10, 8))
sns.heatmap(correlaciones, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title("Mapa de Calor de Correlaciones (¿Qué variables se mueven juntas?)")
plt.show()

# 👉 TAREA AL EJECUTAR ESTA CELDA: 
# Busca los cuadros más rojos (correlación positiva fuerte) 
# y los más azules (correlación negativa fuerte).

# %% [3] AGRUPACIÓN Y RESUMEN (El equivalente a group_by %>% summarise)
# =========================================================
# Pregunta analítica: ¿Qué plataforma genera más estrés y menos sueño?

# Agrupamos por plataforma y calculamos el promedio de varias columnas
resumen_plataformas = df.groupby('platform_usage').agg(
    promedio_horas_uso=('daily_social_media_hours', 'mean'),
    promedio_estres=('stress_level', 'mean'),
    promedio_sueno=('sleep_hours', 'mean'),
    n_usuarios=('age', 'count') # Contamos cuántos usuarios hay por plataforma
).reset_index()

# Ordenamos por nivel de estrés de mayor a menor
resumen_plataformas = resumen_plataformas.sort_values(by='promedio_estres', ascending=False)

print("\n--- RESUMEN POR PLATAFORMA ---")
print(resumen_plataformas.round(2)) # Redondeamos a 2 decimales para que se vea limpio

# %% [4] VISUALIZACIÓN DE DIFERENCIAS POR GÉNERO Y PLATAFORMA
# =========================================================
# Equivalente en R: ggplot(df, aes(x=platform, y=stress, fill=gender)) + geom_boxplot()

plt.figure(figsize=(12, 6))
# Un boxplot nos muestra la mediana, los cuartiles y si hay valores atípicos (outliers)
sns.boxplot(data=df, x='platform_usage', y='stress_level', hue='gender', palette='Set2')

plt.title("Distribución del Estrés por Plataforma y Género")
plt.ylabel("Nivel de Estrés (1-10)")
plt.xlabel("Plataforma")
plt.legend(title="Género")
plt.show()

# %% [5] EL PUNTO DE INFLEXIÓN (Scatterplot con línea de tendencia)
# =========================================================
# Vamos a ver si el sueño realmente baja drásticamente después de ciertas horas de uso

plt.figure(figsize=(10, 6))
sns.regplot(
    data=df, 
    x='daily_social_media_hours', 
    y='sleep_hours', 
    scatter_kws={'alpha':0.3, 'color':'indigo'}, # alpha hace los puntos transparentes
    line_kws={'color':'red', 'linewidth':2}
)

plt.title("Impacto de las Horas de Pantalla en el Sueño")
plt.xlabel("Horas de Uso Diario")
plt.ylabel("Horas de Sueño")
plt.show()