import streamlit as st
st.title("Reparto de gastos")

st.write("Reparte os gastos cos teus amigos")
saida=st.text_input ("Como se chama a saída")
st.header(f"Gastos da actividade: {saida}")
comida = st.number_input("Comida (€)", min_value=0.0)
transporte = st.number_input("Transporte (€)", min_value=0.0)
outros = st.number_input("Outros gastos (€)", min_value=0.0)
entradas = st.number_input("Entradas (€)", min_value=0.0)
persoas = st.slider("Número de persoas", 2, 30,4)

total = comida + transporte + outros
importe = total / persoas

st.divider()
st.header("Resultados")
st.metric("Gasto total", f"{total:.2f} €")
st.metric("Por persoa", f"{importe:.2f} €")

st.subheader("Distribución dos gastos")
gastos = {
    "Categoría": ["Comida", "Transporte", "Outros", "Entradas"],
    "Importe": [comida, transporte, outros, entradas]
}
st.bar_chart(gastos, x="Categoría", y="Importe",
             color="Categoría")
