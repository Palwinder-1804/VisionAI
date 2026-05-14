import cv2

def draw_detections(image, detections):

    for detection in detections:

        x1, y1, x2, y2 = detection["bbox"]

        label = detection["class_name"]

        confidence = detection["confidence"]

        track_id = detection.get(
            "track_id",
            None
        )

        distance = detection.get(
            "distance",
            "N/A"
        )

        color = (0, 255, 0)

        cv2.rectangle(
            image,
            (x1, y1),
            (x2, y2),
            color,
            2
        )

        text = (
            f"{label} "
            f"{confidence} "
            f"ID:{track_id} "
            f"{distance}"
        )

        cv2.putText(
            image,
            text,
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    return image