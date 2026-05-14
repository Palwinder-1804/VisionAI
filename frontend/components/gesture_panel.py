import streamlit as st

def render_gesture(gesture):

    st.subheader("✋ Gesture")

    st.info(
        gesture.get(
            "gesture",
            "No Gesture"
        )
    )