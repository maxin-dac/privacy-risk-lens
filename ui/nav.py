from __future__ import annotations

from html import escape

import streamlit as st

from i18n.catalog import t
from ui.icons import svg

PAGES = [
    ("home", "nav.home"),
    ("import", "nav.import"),
    ("overview", "nav.overview"),
    ("detection", "nav.detection"),
    ("risk", "nav.risk"),
    ("report", "nav.report"),
]

_LOGO_SVG = (
    '<svg class="logo-ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
    '<path d="M12 2l8 3v6c0 5-3.4 8.8-8 11-4.6-2.2-8-6-8-11V5z"/>'
    '</svg>'
)


def _e(value: str) -> str:
    return escape(str(value))


def render_topbar(version: str) -> str:
    lang = st.session_state.get("lang", "fr")
    keys = [key for key, _ in PAGES]
    labels = {key: label for key, label in PAGES}
    current = st.session_state.get("page", "home")
    if current not in keys:
        current = keys[0]
    with st.container(key="suite-topbar"):
        nav_col, language_col, brand_col = st.columns([6.7, 1.1, 2.2])
        with nav_col:
            view = st.segmented_control(
                "nav",
                options=keys,
                default=current,
                format_func=lambda key: t(labels[key], lang),
                label_visibility="collapsed",
                key="suite-nav",
                required=True,
                width="stretch",
            )
        with language_col:
            st.segmented_control(
                t("lang.label", lang),
                options=["fr", "en"],
                format_func=lambda value: value.upper(),
                label_visibility="collapsed",
                key="lang",
                required=True,
            )
        with brand_col:
            version_text = version if version.startswith("v") else f"v{version}"
            st.markdown(
                f'<div class="suite-product"><span class="suite-product-logo">{svg("shield", 22)}</span>'
                f'<span class="suite-product-copy"><strong>{_e(t("app.title", lang))}</strong>'
                f'<small>{_e(version_text)}</small></span></div>',
                unsafe_allow_html=True,
            )
    st.session_state.page = view
    return view
