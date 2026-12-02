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

            # Filtro 1: seleccionar ciudades
            st.subheader("Filtros")

            ciudades_seleccionadas = st.multiselect(
                "Selecciona las ciudades:",
                options=df["Ciudad"].tolist(),
                default=df["Ciudad"].tolist()
            )

            # Filtro 2: rango de temperaturas
            temperatura_min = float(df["Temperatura"].min())
            temperatura_max = float(df["Temperatura"].max())

            rango_temperatura = st.slider(
                "Selecciona el rango de temperatura:",
                min_value=temperatura_min,
                max_value=temperatura_max,
                value=(temperatura_min, temperatura_max)
            )

            # Aplicar filtros
            df_filtrado = df[
                (df["Ciudad"].isin(ciudades_seleccionadas)) &
                (df["Temperatura"] >= rango_temperatura[0]) &
                (df["Temperatura"] <= rango_temperatura[1])
            ]

            st.subheader("Comparación de temperaturas")

            if not df_filtrado.empty:

                fig, ax = plt.subplots()

                ax.bar(
                    df_filtrado["Ciudad"],
                    df_filtrado["Temperatura"]
                )

                ax.set_ylabel("Temperatura (°C)")
                ax.set_xlabel("Ciudad")
                ax.set_title("Temperatura por ciudad")

                st.pyplot(fig)

                st.subheader("Comparación de humedad")

                fig2, ax2 = plt.subplots()

                ax2.bar(
                    df_filtrado["Ciudad"],
                    df_filtrado["Humedad"]
                )

                ax2.set_ylabel("Humedad (%)")
                ax2.set_xlabel("Ciudad")
                ax2.set_title("Humedad por ciudad")

                st.pyplot(fig2)

            else:
                st.warning("No hay ciudades que coincidan con los filtros.")
