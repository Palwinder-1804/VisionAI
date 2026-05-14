import streamlit as st
import pandas as pd
import plotly.express as px

def render_analytics_chart(
    analytics
):

    st.subheader(
        "📊 Detection Analytics"
    )

    if not analytics:
        return

    df = pd.DataFrame({
        "Object": list(
            analytics.keys()
        ),
        "Count": list(
            analytics.values()
        )
    })

    fig = px.bar(
        df,
        x="Object",
        y="Count"
    )

    st.plotly_chart(
        fig,
        width='stretch'
    )