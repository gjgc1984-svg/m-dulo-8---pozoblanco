import plotly.express as px
import streamlit as st

from common.auth import require_login
from common.menu import render_sidebar
from common.ui import page_header, render_print_button, pdf_download_button
from controllers.data_controller import (
    get_juvenil_matches,
    get_juvenil_players,
    get_live_summary,
    get_live_alerts,
)

st.set_page_config(page_title="Análisis juvenil", page_icon="📈", layout="wide")
require_login()
render_sidebar()

page_header(
    "Análisis del Juvenil",
    "Aquí la idea es bajar ya al equipo con el que trabajo más directamente. La página combina SQLite, CSV y datos externos simulados."
)

partidos = get_juvenil_matches()
jugadores = get_juvenil_players()
proximo = get_live_summary()
avisos = get_live_alerts()

st.markdown("### Fuentes de datos")
left, right = st.columns(2)
with left:
    st.write("**Datos de jugadores (SQLite)**")
    st.dataframe(jugadores, use_container_width=True, hide_index=True)
with right:
    st.write("**Datos de partidos (CSV)**")
    st.dataframe(partidos, use_container_width=True, hide_index=True)

st.info(
    f"Próximo partido del juvenil: {proximo['equipo']} vs. {proximo['rival']} - "
    f"{proximo['fecha']} a las {proximo['hora']} en {proximo['campo']}."
)

st.markdown("### Visualizaciones")
fig1 = px.line(
    partidos,
    x="jornada",
    y="puntos_acumulados",
    markers=True,
    title="Evolución de puntos acumulados del Juvenil",
)
st.plotly_chart(fig1, use_container_width=True)

fig2 = px.bar(
    jugadores.sort_values("contribucion_ofensiva", ascending=False).head(8),
    x="jugador",
    y="contribucion_ofensiva",
    hover_data=["goles", "asistencias", "minutos"],
    title="Jugadores más determinantes en producción ofensiva",
)
st.plotly_chart(fig2, use_container_width=True)

fig3 = px.scatter(
    jugadores,
    x="minutos",
    y="promedio",
    size="contribucion_ofensiva",
    color="posicion",
    hover_name="jugador",
    title="Minutos, valoración media y peso ofensivo",
)
st.plotly_chart(fig3, use_container_width=True)

st.markdown("### Lectura rápida del momento")
st.write(
    "Visto de una forma sencilla, esta pantalla permite detectar si el equipo está creciendo en puntos, "
    "qué jugadores están teniendo más peso real y qué perfil está sosteniendo más el rendimiento competitivo."
)
st.dataframe(avisos, use_container_width=True, hide_index=True)

st.markdown("### Acciones")
b1, b2 = st.columns(2)
with b1:
    render_print_button()
with b2:
    pdf_download_button(
        filename="analisis_juvenil.pdf",
        title="Análisis del Juvenil C.D. Pozoblanco",
        paragraphs=[
            "Resumen exportado desde la página de análisis juvenil.",
            f"Total de partidos analizados: {len(partidos)}",
            f"Total de jugadores registrados: {len(jugadores)}",
            "El objetivo de esta vista es apoyar el seguimiento técnico semanal y la toma de decisiones del cuerpo técnico.",
        ],
    )
