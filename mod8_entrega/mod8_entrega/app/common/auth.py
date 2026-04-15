from pathlib import Path
import os
import streamlit as st
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

DEFAULT_USER = os.getenv("APP_USER", "admin")
DEFAULT_PASSWORD = os.getenv("APP_PASSWORD", "admin")

def login_form() -> None:
    st.title("Acceso a la app de cantera")
    st.write(
        "He planteado un acceso sencillo porque el enunciado permite una autenticación simple. "
        "En este caso, el usuario y contraseña exigidos son **admin / admin**."
    )

    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    username = st.text_input("Usuario")
    password = st.text_input("Contraseña", type="password")

    if st.button("Entrar", type="primary", use_container_width=True):
        if username == DEFAULT_USER and password == DEFAULT_PASSWORD:
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success("Acceso correcto. Entrando en la aplicación...")
            st.rerun()
        else:
            st.error("Usuario o contraseña incorrectos.")

def require_login() -> None:
    if not st.session_state.get("logged_in", False):
        st.warning("Debes iniciar sesión para continuar.")
        st.stop()

def logout() -> None:
    for key in ["logged_in", "username"]:
        if key in st.session_state:
            del st.session_state[key]
    st.rerun()
