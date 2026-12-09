"""Streamlit wrapper that displays the single-file portfolio (index.html).

Keep these files together in the repository root:
  app.py, requirements.txt, index.html, Patel_Sarju_Resume.pdf, profile-photo.jpg
"""
import base64
import pathlib

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Patel Sarju | Machine Learning Engineer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's own header/footer and remove page padding so the site fills the screen
st.markdown(
    """
    <style>
      header, footer, #MainMenu {visibility: hidden; height: 0;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      iframe {border: 0; display: block;}
    </style>
    """,
    unsafe_allow_html=True,
)

ROOT = pathlib.Path(__file__).parent


def b64(filename: str) -> str:
    return base64.b64encode((ROOT / filename).read_bytes()).decode()


html = (ROOT / "index.html").read_text(encoding="utf-8")

# The page runs inside an iframe, so relative file links won't resolve.
# Embed the resume and photo directly into the page instead.
html = html.replace(
    'href="Patel_Sarju_Resume.pdf"',
    f'href="data:application/pdf;base64,{b64("Patel_Sarju_Resume.pdf")}"',
)
html = html.replace(
    'src="profile-photo.jpg"',
    f'src="data:image/jpeg;base64,{b64("profile-photo.jpg")}"',
)

# Change the height if you want the frame taller or shorter
components.html(html, height=1000, scrolling=True)
