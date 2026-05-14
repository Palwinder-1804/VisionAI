import streamlit as st

def render_sidebar():

    st.sidebar.title("⚙️ VisionMate AI")

    start_stream = st.sidebar.toggle(
        "Start AI Stream",
        value=True
    )

    confidence = st.sidebar.slider(
        "Confidence Threshold",
        0.1,
        1.0,
        0.5
    )

    selected_model = st.sidebar.selectbox(
        "AI Model",
        [
            "phi3:mini",
            "llama3",
            "mistral"
        ]
    )

    object_filter = st.sidebar.multiselect(
        "Object Filter",
        [
            "person",
            "laptop",
            "phone",
            "book",
            "bottle"
        ],
        default=["person"]
    )

    return {
        "start_stream": start_stream,
        "confidence": confidence,
        "selected_model": selected_model,
        "object_filter": object_filter
    }