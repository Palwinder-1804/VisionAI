import streamlit as st

from components.sidebar import (
    render_sidebar
)

from components.webrtc_stream import (
    render_webrtc_stream
)

from components.live_dashboard import (
    render_live_dashboard
)

from components.ai_chatbox import (
    render_ai_chat
)

st.set_page_config(
    page_title="VisionMate AI",
    page_icon="🤖",
    layout="wide"
)


def load_css():

    with open(
        "styles/custom.css"
    ) as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )


load_css()

render_sidebar()

st.title("🤖 VisionMate AI")

st.markdown(
    "### Intelligent Real-Time Vision Assistant"
)

left_col, right_col = st.columns(
    [2.5, 1]
)

with left_col:

    render_webrtc_stream()

    render_live_dashboard()

with right_col:

    render_ai_chat()