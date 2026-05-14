import copy
import threading

_latest_lock = threading.Lock()

_RESULT_DEFAULTS = {
    "detections": [],
    "alerts": [],
    "gesture": {},
    "analytics": {},
    "counts": {},
    "ocr_text": [],
    "scene_analysis": "",
    "productivity_score": 0,
    "attention_status": "—",
    "session_duration": "—",
    "recommendation": "",
    "fps": 0,
}

latest_result = copy.deepcopy(
    _RESULT_DEFAULTS
)


def replace_latest_result(data):

    merged = {
        **_RESULT_DEFAULTS,
        **data,
    }

    if (
        "analytics" not in data
        and "counts" in data
    ):

        merged["analytics"] = data["counts"]

    with _latest_lock:

        latest_result.clear()

        latest_result.update(merged)


def snapshot_latest_result():

    with _latest_lock:

        return copy.deepcopy(latest_result)
