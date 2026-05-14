import streamlit as st


def render_scene_analysis(
    analysis
):

    st.subheader(
        "🧠 Scene Intelligence"
    )

    if not analysis:

        st.info(
            "No scene analysis"
        )

        return

    st.success(analysis)