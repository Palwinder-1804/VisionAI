import cv2
import numpy as np

from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
)

from app.gestures.gesture_detector import (
    GestureDetector,
)

router = APIRouter()

_gesture_detector = GestureDetector()


@router.post("/detect")
async def detect_gesture(
    file: UploadFile = File(
        ...,
        description="Image file (JPEG/PNG)",
    ),
):

    contents = await file.read()

    np_array = np.frombuffer(
        contents,
        np.uint8,
    )

    image = cv2.imdecode(
        np_array,
        cv2.IMREAD_COLOR,
    )

    if image is None:

        raise HTTPException(
            status_code=400,
            detail="Could not decode image",
        )

    gesture = _gesture_detector.detect_gesture(
        image,
    )

    return {
        "gesture": gesture,
    }
