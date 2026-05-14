from datetime import datetime

from app.database.mongodb import db

class DetectionLogger:

    def save_detection(
        self,
        detections,
        alerts
    ):

        db.detections.insert_one({
            "timestamp": datetime.utcnow(),
            "detections": detections,
            "alerts": alerts
        })