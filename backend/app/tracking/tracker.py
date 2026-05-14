from deep_sort_realtime.deepsort_tracker import (
    DeepSort
)

tracker = DeepSort(max_age=30)

class ObjectTracker:

    def track_objects(
        self,
        detections,
        frame
    ):

        tracks_input = []

        for detection in detections:

            x1, y1, x2, y2 = detection["bbox"]

            confidence = detection["confidence"]

            class_name = detection["class_name"]

            tracks_input.append([
                [x1, y1, x2 - x1, y2 - y1],
                confidence,
                class_name
            ])

        tracks = tracker.update_tracks(
            tracks_input,
            frame=frame
        )

        tracked_detections = []

        for track, detection in zip(
            tracks,
            detections
        ):

            if not track.is_confirmed():
                continue

            detection["track_id"] = track.track_id

            tracked_detections.append(
                detection
            )

        return tracked_detections