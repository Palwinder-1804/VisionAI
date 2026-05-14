from ultralytics import YOLO
from app.core.config import settings

model = YOLO(settings.YOLO_MODEL)