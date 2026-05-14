import streamlit as st

from streamlit_webrtc import (
    webrtc_streamer,
    WebRtcMode,
    RTCConfiguration,
)

from components.video_processor import (
    VideoProcessor
)


_RTC_CONFIGURATION = RTCConfiguration(
    iceServers=[
        {
            "urls": [
                "stun:stun.l.google.com:19302",
            ],
        },
    ],
)


def render_webrtc_stream():

    st.subheader(
        "📹 VisionMate AI Live Feed"
    )

    webrtc_streamer(
        key="visionmate-ai",
        mode=WebRtcMode.SENDRECV,
        rtc_configuration=_RTC_CONFIGURATION,
        video_processor_factory=VideoProcessor,
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True
    )