import streamlit as st


def render_metrics(data):

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "FPS",
            data.get("fps", 0)
        )

    with col2:

        st.metric(
            "Objects",
            len(data.get("detections", []))
        )

    with col3:

        persons = len(
            [
                d
                for d in data.get(
                    "detections",
                    []
                )
                if d["class_name"] == "person"
            ]
        )

        st.metric(
            "Persons",
            persons
        )

    with col4:

        phones = len(
            [
                d
                for d in data.get(
                    "detections",
                    []
                )
                if d["class_name"] == "cell phone"
            ]
        )

        st.metric(
            "Phones",
            phones
        )

    detections = data.get("detections", [])

    with_distance = [
        d
        for d in detections
        if d.get("distance")
    ]

    if with_distance:

        st.caption(
            "Distance is a rough estimate from bounding-box width."
        )
