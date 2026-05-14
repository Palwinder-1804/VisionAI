import streamlit as st

def render_alerts(alerts):

    st.subheader("🚨 Alerts")

    if not alerts:
        st.success("No alerts")

    for alert in alerts:

        st.warning(alert)