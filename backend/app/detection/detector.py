import cv2

from app.detection.yolo_model import model

class ObjectDetector:

    def detect_objects(self, image):

        results = model(image)

        detections = []

        for result in results:

            boxes = result.boxes

            for box in boxes:

                cls_id = int(box.cls[0])
                conf = float(box.conf[0])

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0]
                )

                detections.append({
                    "class_id": cls_id,
                    "class_name": model.names[cls_id],
                    "confidence": round(conf, 2),
                    "bbox": [x1, y1, x2, y2]
                })

        return detections