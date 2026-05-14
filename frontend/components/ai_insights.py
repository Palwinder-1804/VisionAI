import streamlit as st

def render_ai_insights(detections):

    st.subheader("🧠 AI Insights")

    persons = len([
        d for d in detections
        if d["class_name"] == "person"
    ])

    phones = len([
        d for d in detections
        if d["class_name"] == "cell phone"
    ])

    if persons > 0:
        st.success(
            "Human activity detected"
        )

    if phones > 0:
        st.warning(
            "Phone distraction detected"
        )

    if len(detections) > 10:
        st.error(
            "Crowded environment"
        )