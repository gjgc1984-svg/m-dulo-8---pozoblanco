import streamlit as st
from common.auth import logout

def render_sidebar() -> None:
    with st.sidebar:
        st.title("Cantera Pozoblanco")
        st.caption("Coordinación y seguimiento")
        st.write(f"Usuario activo: **{st.session_state.get('username', 'admin')}**")
        st.page_link("main.py", label="Inicio", icon="🏠")
        st.page_link("pages/1_Panel_Cantera.py", label="Panel de cantera", icon="📊")
        st.page_link("pages/2_Analisis_Juvenil.py", label="Análisis juvenil", icon="📈")
        st.divider()
        if st.button("Cerrar sesión", use_container_width=True):
            logout()
