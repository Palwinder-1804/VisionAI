import av
import cv2

from app_processor import (
    process_ai_frame
)


class VideoProcessor:

    def recv(self, frame):

        img = frame.to_ndarray(
            format="bgr24"
        )

        processed = process_ai_frame(
            img
        )

        processed = cv2.cvtColor(
            processed,
            cv2.COLOR_BGR2RGB
        )

        return av.VideoFrame.from_ndarray(
            processed,
            format="rgb24"
        )