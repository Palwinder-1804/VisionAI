from datetime import timedelta

import streamlit as st

from shared_state import snapshot_latest_result

from components.metrics_cards import (
    render_metrics
)

from components.detection_table import (
    render_detection_table
)

from components.ai_insights import (
    render_ai_insights
)

from components.alert_panel import (
    render_alerts
)

from components.gesture_panel import (
    render_gesture
)

from components.analytics_chart import (
    render_analytics_chart
)

from components.ocr_panel import (
    render_ocr_text
)

from components.scene_panel import (
    render_scene_analysis
)

from components.productivity_panel import (
    render_productivity_panel
)

from components.recommendation_panel import (
    render_recommendation
)


@st.fragment(
    run_every=timedelta(
        seconds=0.5
    )
)
def _render_dashboard_body():

    result = snapshot_latest_result()

    detections = result.get(
        "detections",
        []
    )

    alerts = result.get(
        "alerts",
        []
    )

    gesture = result.get(
        "gesture",
        {}
    )

    analytics = result.get(
        "analytics",
        {}
    )

    ocr_text = result.get(
        "ocr_text",
        []
    )

    scene_analysis = result.get(
        "scene_analysis",
        ""
    )

    productivity_score = result.get(
        "productivity_score",
        0
    )

    attention_status = result.get(
        "attention_status",
        "—"
    )

    session_duration = result.get(
        "session_duration",
        "—"
    )

    recommendation = result.get(
        "recommendation",
        ""
    )

    render_metrics(result)

    render_productivity_panel(
        productivity_score,
        attention_status,
        session_duration,
    )

    render_recommendation(
        recommendation
    )

    col1, col2 = st.columns(2)

    with col1:

        render_ai_insights(
            detections
        )

        render_ocr_text(
            ocr_text
        )

    with col2:

        render_alerts(
            alerts
        )

        render_gesture(
            gesture
        )

    render_scene_analysis(
        scene_analysis
    )

    render_analytics_chart(
        analytics
    )

    render_detection_table(
        detections
    )


def render_live_dashboard():

    st.subheader(
        "📊 AI Analytics Dashboard"
    )

    _render_dashboard_body()
