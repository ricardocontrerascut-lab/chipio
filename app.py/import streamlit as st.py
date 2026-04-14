import streamlit as st
from ia import pensar
from generador_app import generar_app
from educador import educar
from normalizador import normalizar
from traductor import traducir
from interpretador import interpretar
from ejecutor import ejecutar

st.set_page_config(page_title="CHIPIO", layout="centered")

st.title("🤖 CHIPIO")
st.info("👋 Hola, soy CHIPIO. Dime qué quieres crear y te ayudo paso a paso")

st.write("### Ejemplos:")
st.write("- Controlar gastos")
st.write("- Registrar ventas")
st.write("- Lista de clientes")

entrada = st.text_area("💬 ¿Qué quieres crear?")

if st.button("🚀 Crear mi aplicación"):

    st.info("🧠 Estoy entendiendo tu idea...")

    # IA genera idea base
    respuesta = pensar(entrada)
    st.write("🧠 CHIPIO dice:")
    st.write(respuesta)

    # Generar app base
    app = generar_app(entrada)

    st.success(f"✅ {app['titulo']} lista")

    st.subheader("🧾 Ingresa los datos:")
    datos = {}

    for campo in app["campos"]:
        datos[campo] = st.text_input(f"Ingrese {campo}")

    if st.button("Guardar"):

        st.success("✅ Datos guardados")

        st.subheader("📊 Resultado:")
        for k, v in datos.items():
            st.write(f"{k}: {v}")