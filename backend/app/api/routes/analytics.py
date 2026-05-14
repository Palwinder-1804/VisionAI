import cv2
import numpy as np

from fastapi import (
    APIRouter,
    File,
    HTTPException,
    UploadFile,
)

from app.services.frame_processor import (
    shared_frame_processor,
)

router = APIRouter()


@router.post("/summary")
async def analytics_summary(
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

    result = shared_frame_processor.process_frame(
        image,
    )

    return {
        "counts": result.get(
            "counts",
            {},
        ),
        "analytics": result.get(
            "analytics",
            {},
        ),
        "productivity_score": result.get(
            "productivity_score",
            0,
        ),
        "attention_status": result.get(
            "attention_status",
            "",
        ),
        "alerts": result.get(
            "alerts",
            [],
        ),
    }
