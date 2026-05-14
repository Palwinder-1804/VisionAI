import pandas as pd
import streamlit as st

def render_detection_table(detections):

    st.subheader("📋 Detection Table")

    if not detections:
        st.info("No detections")
        return

    rows = []

    for detection in detections:

        rows.append({
            "Object": detection["class_name"],
            "Confidence": detection["confidence"],
            "Track ID": detection.get(
                "track_id",
                "-"
            ),
            "Distance": detection.get(
                "distance",
                "N/A"
            )
        })

    df = pd.DataFrame(rows)

    st.dataframe(
        df,
        width='stretch'
    )