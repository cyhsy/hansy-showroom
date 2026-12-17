from pathlib import Path
import base64
import re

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

@st.cache_data
def embedded_page(source: str) -> str:
    # A srcdoc has no static file route. Embed only the hashed site images.
    def inline(match: re.Match) -> str:
        asset = Path(__file__).parent / match[0]
        return "data:image/webp;base64," + base64.b64encode(asset.read_bytes()).decode("ascii")

    return re.sub(r"media/[0-9a-f]{20}\.webp", inline, source)


st.iframe(embedded_page(Path(__file__).with_name("index.html").read_text("utf-8")), height="stretch")
