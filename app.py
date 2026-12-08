
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# CONFIGURACIÓN GENERAL
# ==========================================

st.set_page_config(
    page_title="Dashboard de Plantas Eléctricas",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Dashboard de Plantas de Generación Eléctrica")
st.markdown("""
**Análisis exploratorio de plantas eléctricas a nivel mundial**

Este tablero permite explorar la distribución de las plantas de
generación eléctrica, su capacidad instalada y sus fuentes de energía.
""")

# ==========================================
# CARGA DE DATOS
# ==========================================

@st.cache_data
def cargar_datos():
    df = pd.read_csv("global_power_plant_database.csv")
    return df

try:
    df = cargar_datos()
except Exception as e:
    st.error(f"No se pudo cargar el dataset: {e}")
    st.stop()

# ==========================================
# PREPARACIÓN DE DATOS
# ==========================================

df["fuel1"] = df["fuel1"].fillna("No especificado")
df["country_long"] = df["country_long"].fillna("No especificado")

df["capacity_mw"] = pd.to_numeric(
    df["capacity_mw"], errors="coerce"
)

df["estimated_generation_gwh"] = pd.to_numeric(
    df["estimated_generation_gwh"], errors="coerce"
)

# ==========================================
# SIDEBAR - FILTROS
# ==========================================

st.sidebar.header("🔎 Filtros del análisis")

combustibles = ["Todos"] + sorted(
    df["fuel1"].unique().tolist()
)

combustible_seleccionado = st.sidebar.selectbox(
    "Selecciona el tipo de combustible:",
    combustibles
)

capacidad_min = float(df["capacity_mw"].min())
capacidad_max = float(df["capacity_mw"].max())

rango_capacidad = st.sidebar.slider(
    "Capacidad instalada (MW):",
    min_value=capacidad_min,
    max_value=capacidad_max,
    value=(capacidad_min, capacidad_max)
)

# Aplicar filtros

df_filtrado = df[
    (df["capacity_mw"] >= rango_capacidad[0]) &
    (df["capacity_mw"] <= rango_capacidad[1])
].copy()

if combustible_seleccionado != "Todos":
    df_filtrado = df_filtrado[
        df_filtrado["fuel1"] == combustible_seleccionado
    ]

# ==========================================
# SECCIÓN 1 - EXPLORACIÓN DE DATOS
# ==========================================

st.header("1. Exploración de datos")

st.write(
    "Indicadores generales de las plantas eléctricas "
    "según los filtros seleccionados."
)

col1, col2, col3 = st.columns(3)

cantidad = len(df_filtrado)

media = df_filtrado["capacity_mw"].mean()

desviacion = df_filtrado["capacity_mw"].std()

col1.metric(
    "Cantidad de plantas",
    f"{cantidad:,}"
)

col2.metric(
    "Capacidad promedio",
    f"{media:,.2f} MW" if pd.notna(media) else "Sin datos"
)

col3.metric(
    "Desviación estándar",
    f"{desviacion:,.2f} MW" if pd.notna(desviacion) else "Sin datos"
)

st.subheader("Tabla de plantas eléctricas")

columnas = [
    "country_long",
    "name",
    "fuel1",
    "capacity_mw",
    "estimated_generation_gwh"
]

st.dataframe(
    df_filtrado[columnas],
    use_container_width=True,
    hide_index=True
)

# ==========================================
# SECCIÓN 2 - VISUALIZACIONES
# ==========================================

st.header("2. Visualizaciones")

if df_filtrado.empty:
    st.warning("No existen registros para los filtros seleccionados.")

else:

    # GRÁFICO 1: DISTRIBUCIÓN DE CAPACIDAD

    st.subheader("Gráfico 1. Distribución de la capacidad instalada")

    fig1, ax1 = plt.subplots(figsize=(10, 4))

    ax1.hist(
        df_filtrado["capacity_mw"].dropna(),
        bins=30,
        edgecolor="black"
    )

    ax1.set_xlabel("Capacidad instalada (MW)")
    ax1.set_ylabel("Cantidad de plantas")
    ax1.set_title("Distribución de capacidad de generación")

    st.pyplot(fig1)
    plt.close(fig1)

    # GRÁFICO 2: CAPACIDAD POR COMBUSTIBLE

    st.subheader("Gráfico 2. Capacidad instalada por combustible")

    capacidad_combustible = (
        df_filtrado.groupby("fuel1")["capacity_mw"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig2, ax2 = plt.subplots(figsize=(10, 5))

    capacidad_combustible.sort_values().plot(
        kind="barh",
        ax=ax2
    )

    ax2.set_xlabel("Capacidad instalada (MW)")
    ax2.set_ylabel("Tipo de combustible")
    ax2.set_title("Capacidad instalada según fuente de energía")

    st.pyplot(fig2)
    plt.close(fig2)

    # GRÁFICO 3: PRINCIPALES PAÍSES

    st.subheader("Gráfico 3. Países con mayor capacidad instalada")

    capacidad_pais = (
        df_filtrado.groupby("country_long")["capacity_mw"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig3, ax3 = plt.subplots(figsize=(10, 5))

    capacidad_pais.sort_values().plot(
        kind="barh",
        ax=ax3
    )

    ax3.set_xlabel("Capacidad instalada (MW)")
    ax3.set_ylabel("País")
    ax3.set_title("Los 10 países con mayor capacidad instalada")

    st.pyplot(fig3)
    plt.close(fig3)

# ==========================================
# SECCIÓN 3 - VALIDACIÓN ESTADÍSTICA
# ==========================================

st.header("3. Validación estadística")

st.info("""
En esta sección se incorporará el resultado de la prueba estadística
realizada en la Tarea 3, incluyendo el estadístico obtenido,
el valor p y su interpretación en lenguaje sencillo.

Los resultados deben corresponder exactamente a la prueba
estadística desarrollada anteriormente.
""")

# ==========================================
# SECCIÓN 4 - HALLAZGOS
# ==========================================

st.header("4. Hallazgos del análisis")

st.markdown("""
### ¿Qué analicé?

Se analizaron registros de plantas de generación eléctrica
de diferentes países del mundo mediante el Global Power Plant Database.
La información permite conocer dónde se encuentran estas instalaciones,
qué fuentes de energía utilizan y cuál es su capacidad instalada.
También contiene información sobre generación eléctrica estimada.

### ¿Qué encontré?

Los datos permiten observar diferencias en la capacidad de generación
entre las plantas y los países. También permiten identificar las fuentes
de energía más utilizadas y comparar la capacidad instalada según
el tipo de combustible. Los gráficos presentan estos resultados
y se actualizan cuando se modifican los filtros.

### ¿Qué significa?

Estas diferencias muestran que la infraestructura de generación
eléctrica no se distribuye de manera uniforme. Algunos países
y tipos de combustible concentran una mayor capacidad instalada.
Esta información permite reconocer características de la estructura
energética mundial, aunque por sí sola no explica las causas
de esas diferencias.

### ¿Qué se recomendaría?

Se recomienda utilizar esta información para orientar estudios
más detallados sobre la composición de la matriz energética.
También es conveniente comparar la capacidad instalada con la
generación eléctrica efectiva, revisar la distribución de las fuentes
de energía y actualizar periódicamente los datos.
Las decisiones de planificación deben considerar otros factores,
como la demanda, los costos, la disponibilidad de recursos y
las condiciones ambientales de cada país.
""")

# ==========================================
# PIE DE PÁGINA
# ==========================================

st.divider()

st.caption(
    "Proyecto académico - Tarea 4 | "
    "Dashboard de análisis de plantas de generación eléctrica"
)
