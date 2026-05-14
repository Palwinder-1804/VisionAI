import streamlit as st


def render_recommendation(
    recommendation
):

    st.subheader(
        "🤖 AI Recommendation"
    )

    st.info(recommendation)