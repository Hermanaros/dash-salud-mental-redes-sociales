import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Configuración de página de Streamlit
st.set_page_config(
    page_title="Salud Mental y Uso de Redes Sociales",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilo visual moderno para Seaborn/Matplotlib
sns.set_theme(style="whitegrid", palette="muted")

# Función para cargar datos de forma eficiente
@st.cache_data
def load_data():
    data_folder = "data"
    if not os.path.exists(data_folder):
        return None
    
    files = [f for f in os.listdir(data_folder) if f.endswith('.csv')]
    if not files:
        return None
    
    file_path = os.path.join(data_folder, files[0])
    df = pd.read_csv(file_path)
    return df

# Carga de datos
df = load_data()

# Encabezado principal
st.title("Salud Mental y Uso de Redes Sociales")
st.markdown("""
*Explorando el impacto del consumo digital en el bienestar emocional de los jóvenes.*
---
""")

if df is None:
    st.error("⚠️ No se encontraron archivos CSV en la carpeta `data/`. Ejecuta `python scripts/download_data.py` primero.")
else:
    # ---------------------------------------------------------
    # BARRA LATERAL (FILTROS)
    # ---------------------------------------------------------
    st.sidebar.header("🔍 Filtros de Exploración")
    
    # Filtro de Edad (sabemos que es de 13 a 19 por el EDA)
    rango_edad = st.sidebar.slider(
        "Rango de Edad", 
        min_value=int(df['age'].min()), 
        max_value=int(df['age'].max()), 
        value=(int(df['age'].min()), int(df['age'].max()))
    )
    
    # Filtro de Plataforma
    plataformas = df['platform_usage'].unique().tolist()
    filtro_plataforma = st.sidebar.multiselect("Plataforma Preferida", options=plataformas, default=plataformas)
    
    # Filtro de Género
    generos = df['gender'].unique().tolist()
    filtro_genero = st.sidebar.multiselect("Género", options=generos, default=generos)

    # APLICAR FILTROS (Aquí ocurre la magia de la interactividad)
    df_filtrado = df[
        (df['age'] >= rango_edad[0]) & (df['age'] <= rango_edad[1]) &
        (df['platform_usage'].isin(filtro_plataforma)) &
        (df['gender'].isin(filtro_genero))
    ]
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("Información de la Muestra")
    st.sidebar.write(f"Registros activos: **{len(df_filtrado)}** de {len(df)}")

    # ---------------------------------------------------------
    # KPIs Y MÉTRICAS CLAVE
    # ---------------------------------------------------------
    st.subheader("📌 Indicadores Generales")
    
    col1, col2, col3, col4 = st.columns(4)
    
    # Usamos try/except por si el usuario deselecciona todos los filtros y df_filtrado queda vacío
    try:
        with col1:
            st.metric("Uso Diario Promedio", f"{df_filtrado['daily_social_media_hours'].mean():.1f} hrs/día")
            
        with col2:
            st.metric("Nivel de Estrés", f"{df_filtrado['stress_level'].mean():.1f} / {df_filtrado['stress_level'].max():.0f}")

        with col3:
            st.metric("Horas de Sueño", f"{df_filtrado['sleep_hours'].mean():.1f} hrs")

        with col4:
            st.metric("Pantalla antes de Dormir", f"{df_filtrado['screen_time_before_sleep'].mean():.1f} / {df_filtrado['screen_time_before_sleep'].max():.0f}")
    except ValueError:
        st.warning("⚠️ No hay datos para los filtros seleccionados.")

    st.markdown("---")

    # ---------------------------------------------------------
    # VISUALIZACIÓN PRINCIPAL
    # ---------------------------------------------------------
    st.subheader("📊 Análisis de Distribución y Correlaciones")
    
    tab1, tab2, tab3 = st.tabs(["Uso vs Impacto", "Distribuciones", "Vista Previa de Datos"])
    
    with tab1:
        # Explorador Guiado (Opción 2)
        col_impacto = st.selectbox(
            "Selecciona la variable de impacto a evaluar frente al uso diario de redes:",
            options=['stress_level', 'sleep_hours', 'academic_performance', 'screen_time_before_sleep', 'anxiety_level', 'addiction_level']
        )
        
        # Validamos que haya datos antes de dibujar
        if not df_filtrado.empty:
            fig, ax = plt.subplots(figsize=(10, 5))
            # Scatterplot (los puntos)
            sns.scatterplot(data=df_filtrado, x='daily_social_media_hours', y=col_impacto, alpha=0.5, color="#4F46E5", ax=ax)
            # Línea de tendencia
            sns.regplot(data=df_filtrado, x='daily_social_media_hours', y=col_impacto, scatter=False, color="#E11D48", ax=ax)
            ax.set_title(f"Impacto del Uso de Redes Sociales en {col_impacto.replace('_', ' ').title()}")
            st.pyplot(fig)
        else:
            st.info("Ajusta los filtros para ver el gráfico.")

    with tab2:
        col_x = st.selectbox("Selecciona una variable para ver su distribución:", df.select_dtypes(include=['int64', 'float64']).columns)
        if not df_filtrado.empty:
            fig, ax = plt.subplots(figsize=(10, 4))
            sns.histplot(df_filtrado[col_x], kde=True, color="#0EA5E9", ax=ax)
            st.pyplot(fig)

    with tab3:
        st.dataframe(df_filtrado.head(20), use_container_width=True)