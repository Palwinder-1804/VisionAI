from app.detection.detector import (
    ObjectDetector
)

from app.tracking.tracker import (
    ObjectTracker
)

from app.utils.visualization import (
    draw_detections
)

from app.utils.fps import FPSCounter

from app.depth.depth_estimator import (
    DepthEstimator
)

from app.gestures.gesture_detector import (
    GestureDetector
)

from app.alerts.alert_engine import (
    AlertEngine
)

from app.analytics.analytics_engine import (
    AnalyticsEngine
)

from app.database.detection_logs import (
    DetectionLogger
)

from app.ocr.ocr_engine import (
    OCREngine
)

from app.scene_ai.scene_analyzer import (
    SceneAnalyzer
)

from app.productivity.productivity_engine import (
    ProductivityEngine
)

from app.productivity.attention_analyzer import (
    AttentionAnalyzer
)

from app.productivity.session_tracker import (
    SessionTracker
)

from app.productivity.recommendation_engine import (
    RecommendationEngine
)

detector = ObjectDetector()

tracker = ObjectTracker()

depth_estimator = DepthEstimator()

gesture_detector = GestureDetector()

alert_engine = AlertEngine()

analytics_engine = AnalyticsEngine()

logger = DetectionLogger()

ocr_engine = OCREngine()

scene_analyzer = SceneAnalyzer()

fps_counter = FPSCounter()


class StreamProcessor:

    def process_frame(self, frame):

        detections = detector.detect_objects(
            frame
        )

        tracked = tracker.track_objects(
            detections,
            frame
        )

        depth_data = (
            depth_estimator.estimate_depth(
                tracked
            )
        )

        gesture = (
            gesture_detector.detect_gesture(
                frame
            )
        )

        alerts = (
            alert_engine.generate_alerts(
                depth_data
            )
        )

        analytics = (
            analytics_engine.generate_statistics(
                depth_data
            )
        )

        ocr_text = (
            ocr_engine.extract_text(
                frame
            )
        )

        scene_analysis = (
            scene_analyzer.analyze_scene(
                depth_data,
                ocr_text
            )
        )

        logger.save_detection(
            depth_data,
            alerts
        )

        annotated = draw_detections(
            frame,
            depth_data
        )

        fps = fps_counter.calculate_fps()

        return {
            "frame": annotated,
            "detections": depth_data,
            "gesture": gesture,
            "alerts": alerts,
            "analytics": analytics,
            "ocr_text": ocr_text,
            "scene_analysis": scene_analysis,
            "fps": fps
        }