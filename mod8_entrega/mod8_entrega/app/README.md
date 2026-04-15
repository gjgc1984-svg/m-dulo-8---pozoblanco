# Aplicación Streamlit - Cantera C.D. Pozoblanco

## Enfoque del proyecto
Este proyecto está planteado como una herramienta práctica para el trabajo diario del coordinador de cantera del C.D. Pozoblanco y para el seguimiento específico del equipo juvenil.

La aplicación cumple con lo pedido en la tarea del módulo 8:
- login sencillo con usuario `admin` y contraseña `admin`
- control de sesión con `st.session_state`
- navegación lateral con varias páginas
- conexión a múltiples fuentes de datos
- visualización de tablas y gráficos
- uso de caché
- botón para imprimir
- botón para exportar resultados a PDF

## Estructura
- `.streamlit/`
- `common/`
- `controllers/`
- `models/`
- `pages/`
- `data/`
- `.env`
- `requirements.txt`
- `README.md`

## Fuentes de datos usadas
1. Base de datos SQLite local (`data/cantera.db`)
2. Archivo CSV de partidos del Juvenil (`data/juvenil_partidos.csv`)
3. Archivo JSON usado como API simulada (`data/api_live.json`)

## Usuario de acceso
- usuario: `admin`
- contraseña: `admin`

## Ejecución local
```bash
pip install -r requirements.txt
streamlit run main.py
```

## Despliegue recomendado
La opción más sencilla para completar la entrega es subir este proyecto a GitHub y desplegarlo en Streamlit Cloud.

## Qué te falta para cerrar la entrega del campus
1. Ejecutar la app en tu equipo.
2. Hacer capturas de pantalla reales de las páginas funcionando.
3. Subir el proyecto a GitHub.
4. Publicarlo en Streamlit Cloud y pegar el enlace público en el PDF final.
