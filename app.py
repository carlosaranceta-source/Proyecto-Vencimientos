import pandas as pd
import streamlit as st
import plotly.express as px

url = 'https://github.com/carlosaranceta-source/Tablero-de-Control/raw/refs/heads/main/datos_generales_ficticios.csv'
df = pd.read_csv(url, sep=';', encoding= 'utf-8')

url_mapa = "https://github.com/juliandariogiraldoocampo/ia_taltech/raw/refs/heads/main/fiscalia/datos_mapa.csv"
df_mapa = pd.read_csv(url_mapa)

st.title('Datos Generales Ficticios')
st.dataframe(df)

#Crear la tabla con las columnas seleccionadas y fecha
seleccion_columnas = ['FECHA_HECHOS', 'DELITO', 'ETAPA', 'FISCAL_ASIGNADO', 'DEPARTAMENTO', 'MUNICIPIO_HECHOS']
df = df[seleccion_columnas].sort_values(by='FECHA_HECHOS', ascending=True).reset_index(drop=True)

df['FECHA_HECHOS'] = pd.to_datetime(df['FECHA_HECHOS'], errors='coerce')
#Extraer la fecha sin hora
df['FECHA_HECHOS'] = df['FECHA_HECHOS'].dt.date

conteo_municipios = df['MUNICIPIO_HECHOS'].value_counts()

#Analisis de datos

df_serie_tiempo = df.copy()

#Calculo de municipios con mas delitos
max_municipio = df['MUNICIPIO_HECHOS'].value_counts().index[0].upper()
max_cantidad_municipio = df['MUNICIPIO_HECHOS'].value_counts().iloc[0]

#
etapa_mas_frecuente = df['ETAPA'].value_counts().index[0].upper()

#Ya que value_counts() genera un dataframe ORDENADO, Traigo solo el primer valor .iloc[0]
cant_etapa_mas_frecuente = df['ETAPA'].value_counts().iloc[0]

# CONSTRUIR LA PAGINA
st.set_page_config(page_title="Dasboard de Delitos - Fiscalia", layout="centered")
# St.header("Dashboard de Delitos - Fiscalia")
st.header("Dasboard de Delitos  - Fiscalia")
# st.markdown(f'<center><h2>Dashboard de Delitos - Fiscalia</h2></center>', unsafe_allow_html)
st.dataframe(df)

#st.markdown(f"<h3>Municipios con más delitos: {max_municipio}</h3>", unsafe_allow_html=True)
#st.markdown(f"<h3>Cantidad de Delitos: {max_cantidad_delitos}</h3>", unsafe_allow_html=True)

st.subheader(f'Municipio con mas Delitos: {max_municipio} con {max_cantidad_municipio} reportes')
st.subheader(f'{etapa_mas_frecuente} tiene {cant_etapa_mas_frecuente} registros')
st.subheader('Comportamiento delitos')

delitos = df['DELITO'].value_counts()
st.bar_chart(delitos)

st.subheader('Cantidad de Casos por Departamento')
departamento = df['DEPARTAMENTO'].value_counts()
st.bar_chart(departamento)

st.subheader('Distribucion por Departamentos')
fig = px.pie(
    values=departamento.values,
    names=departamento.index
)
fig.update_traces(textposition='outside', textinfo='percent+label')
fig.update_layout(showlegend=False, height=400)
st.plotly_chart(fig)

df_delitos = df.groupby(['DEPARTAMENTO', 'DELITO']).size().reset_index(name='conteo')
fig = px.bar(df_delitos, x='DEPARTAMENTO', y='conteo', color='DELITO', barmode='stack')
st.plotly_chart(fig)
st.write(df_delitos)


st.subheader("Tipo de Delito")
delitos = df['DELITO'].value_counts()
st.bar_chart(delitos)

st.set_page_config(page_title="Dashboard Delitos - Fiscalía", layout="wide")
st.markdown(
    """
    <style>
        .block-container {
            padding: 1rem 2rem 2rem 2rem;
            max-width: 1600px;
    }
    </stile>
    """,
    unsafe_allow_html=True
)

st.image('img/encabezado.png', use_container_width=True)
st.markdown("#<font color = #3B668C> TITULO </font>", unsafe_allow_html=True)

# MAPA DE DELITOS

fig = px.scatter_map(
    df_mapa,
    lat="Lat",
    lon="Long",
    color="CATEGORIA",
    color_discrete_sequence=px.colors.qualitative.Antique,
	# color_discrete_sequence=px.colors.sequential.Viridis,
	hover_name="NOMBRE",
	size_max=25,
	height=700,
    zoom=12,
	# map_style="open-street-map"
	map_style="carto-darkmatter"
	# map_style="carto-positron"
)
st.plotly_chart(fig)


#Grafico de barras apiladas por departamento y tipó de delito
st.subheader('Delitos por Departamentos')
df_delitos = df.groupby(['DEPARTAMENTO', 'DELITO']).size().reset_index(name='conteo')
fig = px.bar(df_delitos, x='DEPARTAMENTO', y='conteo', color='DELITO', barmode='stack')
st.plotly_chart(fig,key= "bar_departamentos")
fig.update_layout(showlegend=False, height=200)

#CREAR COLUMNAS APILADAS
col1, col2, col3, col4 = st.columns(4)

with col1:

    #TARJETAS
    st.markdown(f"""<h3 style=
                'color: #F2A88D;
                background-color: #FFF6F5;
                border: 2px solid #F2A88D;
                border-radius: 10px; padding: 10px;
                text-align: center'>
                Municipios con mas delitos: {max_municipio}</h3><br>""",
                unsafe_allow_html=True)

with col2:
    ## tARJETA 2 - cANTIDAD DE DELITOS EN EL MUNICIPIO CON MAS DELITOS
    st.markdown(f"""<h3 style=
                'color: #F2A88D;
                background-color: #FFF6F5;
                border: 2px solid #F2A88D;
                border-radius: 10px; padding: 10px;
                text-align: center'>
                con <br> {max_cantidad_municipio} reportes</h3><br>""",
                unsafe_allow_html=True)

with col3:
    ## tARJETA 3 - ETAPA MAS RECURRENTE
    st.markdown(f"""<h3 style=
                'color: #F2A88D;
                background-color: #C3E051;
                border: 2px solid #6B51E0;
                border-radius: 10px; padding: 10px;
                text-align: center'>
                ETAPA MAS RECURRENTE <br> {etapa_mas_frecuente} </h3><br>""",
                unsafe_allow_html=True)    

with col4:
    ## tARJETA 4 - CANTIDAD DE REGISTROS DE LA ETAPA MAS RECURRENTE
    st.markdown(f"""<h3 style=
                'color: #F2A88D;
                background-color: #C3E051;
                border: 2px solid #6B51E0;
                border-radius: 10px; padding: 10px;
                text-align: center'>
                con <br> {cant_etapa_mas_frecuente} registros</h3><br>""",
                unsafe_allow_html=True) 
    
col5, col6 = st.columns(2)

with col5:
    st.subheader('Tipo delitos')
    tipo_delitos = df['DELITO'].value_counts()
    st.bar_chart(tipo_delitos)

with col6:
    st.subheader('Distribuicion por Departamentos')
    departamento = df['DEPARTAMENTO'].value_counts()
    fig = px.pie(
        values=departamento.values, #Para los valores de la torta
        names=departamento.index #Para los nombres de la torta
    )
    fig.update_traces(textposition='outside', textinfo='percent+label')
    fig.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig, key="torta_departamentos")
    
# Seleccional un dato para poderlo visualizar
cols_grafico = ['DELITO', 'ETAPA', 'FISCAL_ASIGNADO', 'DEPARTAMENTO', 'MUNICIPIO_HECHOS']
df_grafico = df[cols_grafico]

st.subheader("Selecciona un Dato para Visualizar")

variable = st.selectbox(
    'Seleccione la variable para el análisis:',
    options=df_grafico.columns
)

# st.subheader('Tipo delitos')

grafico = df_grafico[variable].value_counts()
st.bar_chart(grafico)

if st.checkbox('Mostrar Matriz de Datos'):
    st.subheader('Matriz de Datos')
    st.dataframe(df_grafico)

# Consultar por fiscal asignados

st.header('Consulta por Fiscal Asignado')    
fiscal_consulta = st.selectbox(
    'Seleccione un Fiscal para Consultar :',
    options=df['FISCAL_ASIGNADO'].unique()
)

df_fiscal = df[df['FISCAL_ASIGNADO'] == fiscal_consulta]
st.dataframe(df_fiscal)
