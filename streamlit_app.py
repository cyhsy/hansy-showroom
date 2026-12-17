from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Hansy 翰熙 | 矿山破碎筛分 · 展示版", layout="wide", initial_sidebar_state="collapsed")
st.html("""
<style>
[data-testid="stHeader"] {display:none}
[data-testid="stMainBlockContainer"] {padding:0; max-width:none}
[data-testid="stMain"] {overflow:hidden}
iframe[srcdoc] {border:0; width:100%; height:100dvh !important; display:block}
</style>
""")
st.iframe(Path(__file__).with_name("index.html"), height="stretch")
