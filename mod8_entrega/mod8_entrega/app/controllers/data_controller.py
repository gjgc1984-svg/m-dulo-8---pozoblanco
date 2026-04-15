from pathlib import Path
import json
import pandas as pd
import streamlit as st

from models.sqlite_model import query_df
from models.api_model import read_api_json

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

@st.cache_data(ttl=300)
def get_cantera_resumen():
    equipos = query_df("SELECT COUNT(*) AS equipos FROM equipos")
    jugadores = query_df("SELECT COUNT(*) AS jugadores FROM jugadores")
    juvenil = query_df("SELECT puntos FROM equipos WHERE equipo='Juvenil'")
    asistencia = query_df("SELECT AVG(asistencia_media) AS asistencia_media FROM entrenamientos")
    return {
        "equipos": float(equipos.iloc[0]["equipos"]),
        "jugadores": float(jugadores.iloc[0]["jugadores"]),
        "puntos_juvenil": float(juvenil.iloc[0]["puntos"]),
        "asistencia_media": float(asistencia.iloc[0]["asistencia_media"]),
    }

@st.cache_data(ttl=300)
def get_top_juvenil() -> pd.DataFrame:
    return query_df(
        """
        SELECT jugador, posicion, minutos, goles, asistencias, contribucion_ofensiva, promedio
        FROM jugadores
        WHERE equipo='Juvenil'
        ORDER BY contribucion_ofensiva DESC, minutos DESC
        LIMIT 5
        """
    )

@st.cache_data(ttl=300)
def get_equipos_table() -> pd.DataFrame:
    return query_df("SELECT * FROM equipos ORDER BY categoria, equipo")

@st.cache_data(ttl=300)
def get_entrenamientos_table() -> pd.DataFrame:
    return query_df("SELECT * FROM entrenamientos ORDER BY equipo")

@st.cache_data(ttl=300)
def get_live_summary():
    data = read_api_json()
    return data["proximo_partido"]

@st.cache_data(ttl=300)
def get_live_table() -> pd.DataFrame:
    data = read_api_json()
    return pd.DataFrame(data["clasificacion_resumida"])

@st.cache_data(ttl=300)
def get_live_alerts() -> pd.DataFrame:
    data = read_api_json()
    return pd.DataFrame(data["avisos"])

@st.cache_data(ttl=300)
def get_juvenil_matches() -> pd.DataFrame:
    return pd.read_csv(DATA_DIR / "juvenil_partidos.csv", encoding="utf-8-sig")

@st.cache_data(ttl=300)
def get_juvenil_players() -> pd.DataFrame:
    return query_df("SELECT * FROM jugadores WHERE equipo='Juvenil' ORDER BY minutos DESC")
