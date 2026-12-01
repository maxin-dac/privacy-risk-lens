from __future__ import annotations

import pathlib

import streamlit as st

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def read_css() -> str:
    styles = (ASSETS / "styles.css").read_text(encoding="utf-8")
    suite_styles = ASSETS / "suite.css"
    if suite_styles.exists():
        styles += "\n" + suite_styles.read_text(encoding="utf-8")
    return styles


def load_css() -> None:
    st.markdown(f"<style>{read_css()}</style>", unsafe_allow_html=True)
