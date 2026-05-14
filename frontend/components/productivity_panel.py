import streamlit as st


def render_productivity_panel(
    score,
    attention,
    duration
):

    st.subheader(
        "🎯 Productivity Monitor"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Productivity",
            f"{score}%"
        )

    with col2:

        st.metric(
            "Attention",
            attention
        )

    with col3:

        st.metric(
            "Session",
            duration
        )