from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Cosmic Critter Catch",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        .stApp {
            background:
                radial-gradient(circle at 15% 10%, #fff4ac 0 5%, transparent 18%),
                radial-gradient(circle at 90% 15%, #ffc6e6 0 4%, transparent 16%),
                linear-gradient(150deg, #d9f8ff 0%, #eee4ff 48%, #fff0d2 100%);
        }
        .block-container {
            max-width: 1100px;
            padding: 0.8rem 1rem 1.5rem;
        }
        header, footer, #MainMenu {
            visibility: hidden;
        }
        iframe {
            border-radius: 28px;
            box-shadow: 0 24px 60px rgba(73, 45, 120, 0.18);
        }
    </style>
    """,
    unsafe_allow_html=True,
)

game_html = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
components.html(game_html, height=820, scrolling=False)
