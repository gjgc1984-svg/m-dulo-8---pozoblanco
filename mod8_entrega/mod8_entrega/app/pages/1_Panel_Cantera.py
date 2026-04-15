import plotly.express as px
import streamlit as st

from common.auth import require_login
from common.menu import render_sidebar
from common.ui import page_header, render_print_button, pdf_download_button
from controllers.data_controller import (
    get_equipos_table,
    get_entrenamientos_table,
    get_live_table,
    get_live_alerts,
)

st.set_page_config(page_title="Panel cantera", page_icon="📊", layout="wide")
require_login()
render_sidebar()

page_header(
    "Panel de cantera",
    "En esta página combino una fuente SQL local con una fuente tipo API en JSON para revisar de forma rápida la situación general de la base."
)

equipos = get_equipos_table()
entrenos = get_entrenamientos_table()
clasif = get_live_table()
avisos = get_live_alerts()

st.markdown("### Datos desde SQLite")
col1, col2 = st.columns(2)
with col1:
    st.dataframe(equipos, use_container_width=True, hide_index=True)
with col2:
    st.dataframe(entrenos, use_container_width=True, hide_index=True)

st.markdown("### Datos desde API simulada")
col3, col4 = st.columns(2)
with col3:
    st.dataframe(clasif, use_container_width=True, hide_index=True)
with col4:
    st.dataframe(avisos, use_container_width=True, hide_index=True)

st.markdown("### Visualizaciones")
fig1 = px.bar(
    equipos,
    x="equipo",
    y=["gf", "gc"],
    barmode="group",
    title="Goles a favor y en contra por equipo",
)
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(
    entrenos,
    x="equipo",
    y="asistencia_media",
    title="Asistencia media a entrenamientos",
)
st.plotly_chart(fig2, use_container_width=True)

st.markdown("### Acciones")
a1, a2 = st.columns(2)
with a1:
    render_print_button()
with a2:
    pdf_download_button(
        filename="panel_cantera.pdf",
        title="Panel de cantera C.D. Pozoblanco",
        paragraphs=[
            "Resumen generado desde la página de panel de cantera.",
            "Esta vista mezcla datos de la base SQLite y una API simulada en JSON.",
            "El objetivo es que la coordinación tenga una foto rápida de equipos, entrenamientos y avisos semanales.",
        ],
    )
