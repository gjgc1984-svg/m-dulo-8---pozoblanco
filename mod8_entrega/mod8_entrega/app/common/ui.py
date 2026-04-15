from io import BytesIO
from typing import Iterable

import streamlit as st
import streamlit.components.v1 as components
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

def page_header(title: str, subtitle: str) -> None:
    st.title(title)
    st.caption(subtitle)
    st.divider()

def render_print_button(label: str = "Imprimir página") -> None:
    components.html(
        f"""
        <div style="margin: 0.25rem 0 1rem 0;">
            <button onclick="window.print()" style="
                background:#0f766e;
                color:white;
                border:none;
                padding:0.65rem 1rem;
                border-radius:8px;
                cursor:pointer;
                width:100%;
                font-weight:600;
            ">{label}</button>
        </div>
        """,
        height=55,
    )

def build_pdf_bytes(title: str, paragraphs: Iterable[str]) -> bytes:
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4
    y = height - 2.2 * cm

    c.setFont("Helvetica-Bold", 16)
    c.drawString(2 * cm, y, title)
    y -= 1.2 * cm

    c.setFont("Helvetica", 11)
    for paragraph in paragraphs:
        for line in str(paragraph).split("\n"):
            if y < 2.5 * cm:
                c.showPage()
                y = height - 2.2 * cm
                c.setFont("Helvetica", 11)
            c.drawString(2 * cm, y, line[:110])
            y -= 0.55 * cm
        y -= 0.25 * cm

    c.save()
    return buffer.getvalue()

def pdf_download_button(filename: str, title: str, paragraphs: Iterable[str]) -> None:
    pdf_bytes = build_pdf_bytes(title, paragraphs)
    st.download_button(
        "Exportar resultados a PDF",
        data=pdf_bytes,
        file_name=filename,
        mime="application/pdf",
        use_container_width=True,
    )
