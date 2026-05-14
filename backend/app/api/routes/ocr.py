import cv2
import numpy as np

from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
)

router = APIRouter()

_ocr_route_engine = None


def _get_ocr_route_engine():

    global _ocr_route_engine

    if _ocr_route_engine is None:

        from app.ocr.ocr_engine import (
            OCREngine,
        )

        _ocr_route_engine = OCREngine()

    return _ocr_route_engine


@router.post("/extract")
async def extract_ocr(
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

    try:

        engine = _get_ocr_route_engine()

        lines = engine.extract_text(image)

    except Exception as exc:

        raise HTTPException(
            status_code=503,
            detail=f"OCR engine error: {exc}",
        ) from exc

    return {
        "ocr_text": lines,
    }
