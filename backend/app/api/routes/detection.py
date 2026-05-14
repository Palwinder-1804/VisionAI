import cv2
import numpy as np

from fastapi import APIRouter, UploadFile, File

from app.services.frame_processor import (
    shared_frame_processor,
)

router = APIRouter()

processor = shared_frame_processor

@router.post("/detect")

async def detect_image(
    file: UploadFile = File(...)
):

    contents = await file.read()

    np_array = np.frombuffer(
        contents,
        np.uint8
    )

    image = cv2.imdecode(
        np_array,
        cv2.IMREAD_COLOR
    )

    result = processor.process_frame(image)

    return result