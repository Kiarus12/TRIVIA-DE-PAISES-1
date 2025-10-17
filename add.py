import streamlit as st
import random

st.set_page_config(page_title="Trivia de Países 🌍", page_icon="🌎", layout="centered")

st.title("🌍 Trivia de Países")
st.write("Pon a prueba tus conocimientos de geografía. ¿Sabes cuál es la capital de cada país?")

# --- Base de datos de países y capitales ---
paises = {
    "Perú": "Lima",
    "Argentina": "Buenos Aires",
    "Chile": "Santiago",
    "Brasil": "Brasilia",
    "Colombia": "Bogotá",
    "México": "Ciudad de México",
    "España": "Madrid",
    "Francia": "París",
    "Italia": "Roma",
    "Japón": "Tokio",
    "Alemania": "Berlín",
    "Canadá": "Ottawa",
    "Australia": "Canberra",
    "Egipto": "El Cairo",
    "China": "Pekín",
    "India": "Nueva Delhi",
    "Estados Unidos": "Washington D. C.",
    "Reino Unido": "Londres",
    "Sudáfrica": "Pretoria",
    "Corea del Sur": "Seúl"
}

# --- Inicializar puntuación y país ---
if "puntuacion" not in st.session_state:
    st.session_state.puntuacion = 0
if "pais_actual" not in st.session_state:
    st.session_state.pais_actual = random.choice(list(paises.keys()))

# --- Mostrar país ---
st.subheader(f"¿Cuál es la capital de **{st.session_state.pais_actual}**?")

# --- Entrada del usuario ---
respuesta = st.text_input("Escribe tu respuesta aquí:")

# --- Botón para verificar ---
if st.button("Verificar respuesta"):
    capital_correcta = paises[st.session_state.pais_actual]
    if respuesta.strip().lower() == capital_correcta.lower():
        st.success(f"✅ ¡Correcto! La capital de {st.session_state.pais_actual} es {capital_correcta}.")
        st.session_state.puntuacion += 1
    else:
        st.error(f"❌ Incorrecto. La capital de {st.session_state.pais_actual} es {capital_correcta}.")

# --- Mostrar puntuación ---
st.write(f"🎯 **Puntuación actual:** {st.session_state.puntuacion}")

# --- Botón para nueva pregunta ---
if st.button("Siguiente pregunta"):
    st.session_state.pais_actual = random.choice(list(paises.keys()))
    st.experimental_rerun()
