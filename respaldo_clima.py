# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:13:10 2026

@author: cvera
"""

import requests
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Titulo de la aplicacion
st.title("Analisis de datos climaticos de Chile")

st.write("Consulta y compara el clima de cuatro ciudades de Chile.")

# Clave de OpenWeather
api_key = st.secrets["OPENWEATHER_API_KEY"]

# Direccion de la API
url = "https://api.openweathermap.org/data/2.5/weather"

# Ciudades que analizaremos
ciudades = ["Concepcion", "Santiago", "Temuco", "Valdivia"]

# Guardar los datos para que no desaparezcan
if "df_clima" not in st.session_state:
    st.session_state.df_clima = pd.DataFrame()

# Boton para consultar el clima
if st.button("Consultar clima"):

    lista_datos = []

    # Recorrer las ciudades
    for ciudad in ciudades:

        parametros = {
            "q": ciudad,
            "appid": api_key,
            "units": "metric",
            "lang": "es"}
        

        # Consultar la API
        respuesta = requests.get(url, params=parametros)

        if respuesta.status_code == 200:

            datos = respuesta.json()

            registro = {
                "Ciudad": datos["name"],
                "Temperatura": datos["main"]["temp"],
                "Humedad": datos["main"]["humidity"],
                "Clima": datos["weather"][0]["description"]}
            

            lista_datos.append(registro)

        else:
            st.error(f"Error en {ciudad}: {respuesta.status_code}")

    # Guardar los resultados
    st.session_state.df_clima = pd.DataFrame(lista_datos)


# Mostrar los resultados guardados
df = st.session_state.df_clima

if not df.empty:

    st.subheader("Resultados del clima")
    st.dataframe(df)

    # Filtros
    st.subheader("Filtros")

    ciudades_seleccionadas = st.multiselect(
        "Selecciona las ciudades:",
        options=df["Ciudad"].tolist(),
        default=df["Ciudad"].tolist())
    

    temperatura_min = float(df["Temperatura"].min())
    temperatura_max = float(df["Temperatura"].max())

    rango_temperatura = st.slider(
        "Selecciona el rango de temperatura:",
        min_value=temperatura_min,
        max_value=temperatura_max,
        value=(temperatura_min, temperatura_max))
    

    # Aplicar filtros
    df_filtrado = df[
        (df["Ciudad"].isin(ciudades_seleccionadas)) &
        (df["Temperatura"] >= rango_temperatura[0]) &
        (df["Temperatura"] <= rango_temperatura[1])]
    

    if not df_filtrado.empty:

        # Grafico de temperaturas
        st.subheader("Comparación de temperaturas")

        fig, ax = plt.subplots()

        ax.bar(
            df_filtrado["Ciudad"],
            df_filtrado["Temperatura"])
        

        ax.set_ylabel("Temperatura (°C)")
        ax.set_xlabel("Ciudad")
        ax.set_title("Temperatura por ciudad")

        st.pyplot(fig)
        plt.close(fig)

        # Grafico de humedad
        st.subheader("Comparación de humedad")

        fig2, ax2 = plt.subplots()

        ax2.bar(
            df_filtrado["Ciudad"],
            df_filtrado["Humedad"])
        

        ax2.set_ylabel("Humedad (%)")
        ax2.set_xlabel("Ciudad")
        ax2.set_title("Humedad por ciudad")

        st.pyplot(fig2)
        plt.close(fig2)

    else:
        st.warning("No hay ciudades que coincidan con los filtros.")

else:
    st.info("Presiona 'Consultar clima' para obtener los datos.")
