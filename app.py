import streamlit as st
import requests

st.title("Consulta de clima - El Salvador")

departamentos = [
    "Seleccione un departamento",
    "Ahuachapán",
    "Santa Ana",
    "Sonsonate",
    "Chalatenango",
    "La Libertad",
    "San Salvador",
    "Cuscatlán",
    "La Paz",
    "Cabañas",
    "San Vicente",
    "Usulután",
    "San Miguel",
    "Morazán",
    "La Unión"
]

departamento = st.selectbox("Seleccione un departamento:", departamentos)

API_KEY = "1e19f9811b01468011dbf95507ac04a8"

if st.button("Ver clima"):
    if departamento != "Seleccione un departamento":
        url = f"https://api.openweathermap.org/data/2.5/weather?q={departamento},SV&appid={API_KEY}&units=metric&lang=es"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            info = {
                "departamento": data["name"],
                "temperatura (°C)": data["main"]["temp"],
                "humedad (%)": data["main"]["humidity"],
                "país": data["sys"]["country"],
                "descripción": data["weather"][0]["description"]
            }

            st.subheader(f"Clima en {info['departamento']}, {info['país']}")
            st.write(f"**Temperatura:** {info['temperatura (°C)']} °C")
            st.write(f"**Humedad:** {info['humedad (%)']} %")
            st.write(f"**Descripción:** {info['descripción'].capitalize()}")
        else:
            st.error("No se encontró información para ese departamento.")
            st.error(f"Código de respuesta: {response.status_code}")
    else:
        st.warning("Por favor seleccione un departamento.")
