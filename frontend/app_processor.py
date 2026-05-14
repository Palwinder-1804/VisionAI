import time
import threading

import cv2
import requests

from shared_state import (
    replace_latest_result,
    snapshot_latest_result,
)

API_URL = (
    "http://127.0.0.1:8000/detection/detect"
)

_MIN_DETECT_INTERVAL = 0.35
_last_detect_at = 0.0
_detect_schedule_lock = threading.Lock()


def _draw_boxes(frame, detections):

    for detection in detections:

        x1, y1, x2, y2 = detection["bbox"]

        label = detection["class_name"]

        confidence = detection["confidence"]

        distance = detection.get("distance")

        label_text = (
            f"{label} {confidence}"
        )

        if distance:

            label_text = (
                f"{label_text} | {distance}"
            )

        cv2.rectangle(
            frame,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            label_text,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0, 255, 0),
            2
        )


def _send_request(buffer):
    try:
        t0 = time.monotonic()
        response = requests.post(
            API_URL,
            files={
                "file": (
                    "frame.jpg",
                    buffer.tobytes(),
                    "image/jpeg"
                )
            },
            timeout=5
        )
        response.raise_for_status()
        result = response.json()
        dt = time.monotonic() - t0
        result["fps"] = round(1.0 / dt, 1) if dt > 0 else 0
        replace_latest_result(result)
    except Exception as e:
        print(f"Frame Processing Error: {e}")

def process_ai_frame(frame):

    global _last_detect_at

    now = time.monotonic()

    with _detect_schedule_lock:
        should_detect = (
            now - _last_detect_at
        ) >= _MIN_DETECT_INTERVAL
        if should_detect:
            _last_detect_at = now

    snap = snapshot_latest_result()
    _draw_boxes(
        frame,
        snap.get("detections", [])
    )

    if should_detect:
        _, buffer = cv2.imencode(".jpg", frame)
        threading.Thread(target=_send_request, args=(buffer,)).start()

    return frame