from fastapi import APIRouter

from app.api.routes import (
    ai_chat,
    alerts,
    analytics,
    detection,
    gestures,
    health,
    ocr,
    scene_ai,
    websocket_stream,
)

router = APIRouter()

router.include_router(
    detection.router,
    prefix="/detection",
    tags=["Detection"],
)

router.include_router(
    ai_chat.router,
    prefix="/ai",
    tags=["AI Assistant"],
)

router.include_router(
    health.router,
    tags=["Health"],
)

router.include_router(
    websocket_stream.router,
    tags=["WebSocket"],
)

router.include_router(
    ocr.router,
    prefix="/ocr",
    tags=["OCR"],
)

router.include_router(
    scene_ai.router,
    prefix="/scene",
    tags=["Scene AI"],
)

router.include_router(
    analytics.router,
    prefix="/analytics",
    tags=["Analytics"],
)

router.include_router(
    alerts.router,
    prefix="/alerts",
    tags=["Alerts"],
)

router.include_router(
    gestures.router,
    prefix="/gestures",
    tags=["Gestures"],
)
