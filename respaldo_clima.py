# -*- coding: utf-8 -*-
"""
Created on Tue Dec  1 21:13:10 2026

@author: cvera
"""

import requests
import pandas as pd
import streamlit as st

# Titulo de la aplicacion
st.title("Analisis de datos climaticos de Chile")


st.write("Consulta y compara el clima de cuatro ciudades de Chile.")

# Clave de OpenWeather
api_key = st.secrets["OPENWEATHER_API_KEY"]

# Direccion de la API
url = "https://api.openweathermap.org/data/2.5/weather"

# Ciudades que analizaremos
ciudades = ["Concepcion", "Santiago", "Temuco", "Valdivia"]

# Boton para consultar el clima
if st.button("Consultar clima"):

    # Lista para guardar los datos
    lista_datos = []

    # Recorrer las ciudades
    for ciudad in ciudades:

        # Parametros de la consulta
        parametros = {
            "q": ciudad,
            "appid": api_key,
            "units": "metric",
            "lang": "es"
        }

        # Consultar la API
        respuesta = requests.get(url, params=parametros)

        # Comprobar la respuesta
        if respuesta.status_code == 200:

            datos = respuesta.json()

            registro = {
                "Ciudad": datos["name"],
                "Temperatura": datos["main"]["temp"],
                "Humedad": datos["main"]["humidity"],
                "Clima": datos["weather"][0]["description"]
            }

            lista_datos.append(registro)

        else:
            st.error(f"Error en {ciudad}: {respuesta.status_code} - {respuesta.text}")

    # Crear tabla con Pandas
    df = pd.DataFrame(lista_datos)

    # Mostrar resultados
    if not df.empty:
        st.subheader("Resultados del clima")
        st.dataframe(df)
