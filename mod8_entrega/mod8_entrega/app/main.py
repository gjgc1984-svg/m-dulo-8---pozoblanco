import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

from common.auth import login_form, require_login
from common.menu import render_sidebar
from common.ui import page_header, render_print_button, pdf_download_button
from controllers.data_controller import (
    get_cantera_resumen,
    get_live_summary,
    get_top_juvenil,
)

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

st.set_page_config(
    page_title="Cantera C.D. Pozoblanco",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

if not st.session_state.get("logged_in", False):
    login_form()
    st.stop()

require_login()
render_sidebar()

page_header(
    "Panel general de cantera",
    "Aplicación pensada para el seguimiento interno de la cantera del C.D. Pozoblanco, "
    "con una mirada práctica desde la coordinación de equipos y el trabajo diario con el juvenil."
)

resumen = get_cantera_resumen()
live = get_live_summary()
top = get_top_juvenil()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Equipos analizados", int(resumen["equipos"]))
col2.metric("Jugadores registrados", int(resumen["jugadores"]))
col3.metric("Puntos del Juvenil", int(resumen["puntos_juvenil"]))
col4.metric("Asistencia media cantera", f'{resumen["asistencia_media"]:.0f}%')

st.markdown("### Visión rápida")
left, right = st.columns((2, 1))
with left:
    st.write(
        "La idea de esta aplicación es tener en una sola herramienta una foto rápida de cómo va la cantera, "
        "qué está pasando con el juvenil y qué avisos pueden afectar a la planificación semanal."
    )
    st.dataframe(top, use_container_width=True, hide_index=True)
with right:
    st.info(
        f"**Próximo partido**\n\n"
        f"{live['equipo']} vs. {live['rival']}\n\n"
        f"Fecha: {live['fecha']} - {live['hora']}\n\n"
        f"Campo: {live['campo']}"
    )

st.markdown("### Acciones rápidas")
btn_col1, btn_col2 = st.columns(2)
with btn_col1:
    render_print_button("Imprimir esta página")
with btn_col2:
    resumen_txt = (
        "Resumen general de cantera\n"
        f"- Equipos analizados: {int(resumen['equipos'])}\n"
        f"- Jugadores registrados: {int(resumen['jugadores'])}\n"
        f"- Puntos del Juvenil: {int(resumen['puntos_juvenil'])}\n"
        f"- Asistencia media: {resumen['asistencia_media']:.0f}%\n"
    )
    pdf_download_button(
        filename="resumen_cantera_pozoblanco.pdf",
        title="Resumen general de cantera",
        paragraphs=[
            "Documento generado desde la aplicación Streamlit del módulo 8.",
            resumen_txt,
            "Este panel está orientado al trabajo diario de coordinación y al seguimiento del equipo juvenil.",
        ],
    )
