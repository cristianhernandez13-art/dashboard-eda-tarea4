
# ⚡ Dashboard de Plantas de Generación Eléctrica

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un dashboard interactivo utilizando Python y Streamlit para realizar la exploración y visualización de datos del Global Power Plant Database.

El análisis permite conocer la distribución de las plantas de generación eléctrica a nivel mundial, identificar los principales tipos de combustible utilizados y comparar la capacidad instalada de generación entre diferentes países.

La aplicación facilita la consulta de información mediante filtros interactivos, indicadores estadísticos, tablas y gráficos que permiten comprender los datos de una manera sencilla y accesible para usuarios técnicos y no técnicos.

## 2. Dataset utilizado

**Nombre:** Global Power Plant Database.

**Archivo:** `global_power_plant_database.csv`

El conjunto de datos contiene información sobre plantas de generación eléctrica de diferentes países.

Variables principales utilizadas:

- `country_long`: país donde se encuentra la planta.
- `fuel1`: tipo de combustible utilizado.
- `capacity_mw`: capacidad instalada en megavatios.
- `estimated_generation_gwh`: generación eléctrica estimada.
- `name`: nombre de la planta eléctrica.

## 3. Funcionalidades del dashboard

La aplicación cuenta con las siguientes funcionalidades:

- Filtro interactivo por tipo de combustible.
- Filtro por capacidad instalada.
- Indicadores de cantidad de plantas, capacidad promedio y desviación estándar.
- Tabla interactiva de registros.
- Gráfico de distribución de capacidad instalada.
- Comparación de capacidad por tipo de combustible.
- Identificación de países con mayor capacidad instalada.
- Sección de hallazgos y recomendaciones.

## 4. Tecnologías utilizadas

- Python.
- Streamlit.
- Pandas.
- Matplotlib.
- GitHub.
- Streamlit Community Cloud.

## 5. Estructura del proyecto

```text
dashboard-eda-tarea4/
│
├── app.py
├── global_power_plant_database.csv
├── requirements.txt
└── README.md
```

## 6. Instalación y ejecución local

Para ejecutar el proyecto localmente, se deben seguir estos pasos:

**Paso 1.** Clonar el repositorio:

```bash
git clone URL_DEL_REPOSITORIO
```

**Paso 2.** Ingresar a la carpeta:

```bash
cd dashboard-eda-tarea4
```

**Paso 3.** Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

**Paso 4.** Ejecutar la aplicación:

```bash
python -m streamlit run app.py
```

**Paso 5.** Abrir el navegador en:

```text
http://localhost:8501
```

## 7. Hallazgos principales

El análisis permite explorar diferentes características de la generación eléctrica mundial:

1. Identificar los tipos de combustible utilizados en las plantas de generación eléctrica.
2. Comparar la capacidad instalada entre las diferentes fuentes de energía.
3. Reconocer los países que concentran una mayor capacidad de generación eléctrica.
4. Examinar las diferencias de capacidad entre las plantas registradas.
5. Facilitar la exploración de los datos mediante filtros interactivos.

## 8. Enlaces del proyecto

**Dashboard publicado en Streamlit:**

[Pegar aquí la URL de Streamlit]

**Repositorio del código fuente en GitHub:**

[Pegar aquí la URL de GitHub]

## 9. Autor

**Estudiante:** Cristian David Hernández Fagua

**Universidad:** Universidad Nacional Abierta y a Distancia (UNAD).

**Actividad:** Tarea 4 – Comunicación de resultados mediante dashboard interactivo.

**Año:** 2026.

