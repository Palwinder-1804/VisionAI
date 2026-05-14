import copy
import time

import cv2

from app.detection.detector import (
    ObjectDetector,
)

from app.detection.object_counter import (
    ObjectCounter,
)

from app.alerts.alert_engine import (
    AlertEngine,
)

from app.depth.depth_estimator import (
    DepthEstimator,
)

from app.gestures.gesture_detector import (
    GestureDetector,
)

from app.scene_ai.scene_analyzer import (
    SceneAnalyzer,
)

detector = ObjectDetector()

counter = ObjectCounter()

alert_engine = AlertEngine()

depth_estimator = DepthEstimator()

gesture_detector = GestureDetector()

scene_analyzer = SceneAnalyzer()


class FrameProcessor:

    OCR_INTERVAL = 2.2

    SCENE_INTERVAL = 14.0

    OCR_MAX_WIDTH = 960

    def __init__(self):

        self._last_ocr_time = 0.0

        self._last_scene_time = 0.0

        self._cached_ocr_lines = []

        self._cached_scene = ""

        self._ocr_engine = None

        self._ocr_unavailable = False

    def _ensure_ocr_engine(self):

        if self._ocr_unavailable:

            return None

        if self._ocr_engine is None:

            try:

                from app.ocr.ocr_engine import (
                    OCREngine,
                )

                self._ocr_engine = OCREngine()

            except Exception as exc:

                print(
                    f"OCR unavailable: {exc}"
                )

                self._ocr_unavailable = True

                return None

        return self._ocr_engine

    @staticmethod
    def _auxiliary_insights(
        detections,
        gesture,
        alerts,
        scene_text,
    ):

        phones = len(
            [
                d
                for d in detections
                if d.get("class_name")
                == "cell phone"
            ]
        )

        persons = len(
            [
                d
                for d in detections
                if d.get("class_name")
                == "person"
            ]
        )

        productivity_score = max(
            5,
            min(
                100,
                90
                - phones * 20
                - max(0, persons - 2) * 6,
            ),
        )

        if phones > 0:

            attention_status = "Distracted"

        elif persons > 4:

            attention_status = "Busy environment"

        else:

            attention_status = "Focused"

        session_duration = "Live session"

        if alerts:

            recommendation = alerts[0]

        else:

            recommendation = (
                "Keep the camera steady and lighting even "
                "for best detection and OCR."
            )

        if scene_text:

            tail = (
                scene_text.strip().split("\n")[-1].strip()
            )

            if len(tail) > 12:

                recommendation = tail[:280]

        return (
            int(productivity_score),
            attention_status,
            session_duration,
            recommendation,
        )

    def process_frame(self, image):

        now = time.monotonic()

        if image is None or image.size == 0:

            return {
                "detections": [],
                "counts": {},
                "analytics": {},
                "alerts": [],
                "gesture": {"gesture": "No Gesture"},
                "ocr_text": list(self._cached_ocr_lines),
                "scene_analysis": self._cached_scene
                or "No scene data.",
                "productivity_score": 0,
                "attention_status": "—",
                "session_duration": "—",
                "recommendation": "",
                "fps": 0,
            }

        detections = detector.detect_objects(
            image
        )

        detections = copy.deepcopy(
            detections
        )

        depth_estimator.estimate_depth(
            detections
        )

        counts = counter.count_objects(
            detections
        )

        alerts = alert_engine.generate_alerts(
            detections
        )

        gesture = gesture_detector.detect_gesture(
            image
        )

        ocr_lines = list(
            self._cached_ocr_lines
        )

        ocr_engine = self._ensure_ocr_engine()

        if (
            ocr_engine is not None
            and (
                now - self._last_ocr_time
            )
            >= self.OCR_INTERVAL
        ):

            try:

                h, w = image.shape[:2]

                scale = min(
                    1.0,
                    self.OCR_MAX_WIDTH / max(w, 1),
                )

                if scale < 1.0:

                    small = cv2.resize(
                        image,
                        (
                            int(w * scale),
                            int(h * scale),
                        ),
                    )

                else:

                    small = image

                ocr_lines = ocr_engine.extract_text(
                    small
                )

                self._cached_ocr_lines = ocr_lines

                self._last_ocr_time = now

            except Exception as exc:

                print(f"OCR error: {exc}")

        scene_text = self._cached_scene

        if (
            now - self._last_scene_time
        ) >= self.SCENE_INTERVAL:

            if not detections and not ocr_lines:

                scene_text = (
                    "No objects or readable text "
                    "in the current view."
                )

                self._cached_scene = scene_text

                self._last_scene_time = now

            else:

                try:

                    scene_text = (
                        scene_analyzer.analyze_scene(
                            detections,
                            ocr_lines,
                        )
                    )

                    self._cached_scene = scene_text

                    self._last_scene_time = now

                except Exception as exc:

                    scene_text = (
                        self._cached_scene
                        or f"Scene analysis error: {exc}"
                    )

                    self._last_scene_time = now

        (
            productivity_score,
            attention_status,
            session_duration,
            recommendation,
        ) = self._auxiliary_insights(
            detections,
            gesture,
            alerts,
            scene_text,
        )

        return {
            "detections": detections,
            "counts": counts,
            "analytics": counts,
            "alerts": alerts,
            "gesture": gesture,
            "ocr_text": ocr_lines,
            "scene_analysis": scene_text,
            "productivity_score": productivity_score,
            "attention_status": attention_status,
            "session_duration": session_duration,
            "recommendation": recommendation,
            "fps": 0,
        }


shared_frame_processor = FrameProcessor()
