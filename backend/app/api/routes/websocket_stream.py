import cv2
import base64

from fastapi import (
    APIRouter,
    WebSocket,
    WebSocketDisconnect
)

from app.services.stream_processor import (
    StreamProcessor
)

router = APIRouter()

processor = StreamProcessor()

@router.websocket("/ws/live")
async def websocket_stream(websocket: WebSocket):

    await websocket.accept()

    cap = cv2.VideoCapture(
        0,
        cv2.CAP_DSHOW
    )

    if not cap.isOpened():

        await websocket.close()

        return

    try:

        while True:

            success, frame = cap.read()

            if not success:
                break

            result = processor.process_frame(
                frame
            )

            _, buffer = cv2.imencode(
                ".jpg",
                result["frame"]
            )

            frame_base64 = base64.b64encode(
                buffer
            ).decode("utf-8")

            await websocket.send_json({
                "frame": frame_base64,
                "detections": result["detections"],
                "fps": result["fps"]
            })

    except WebSocketDisconnect:

        print("Client disconnected")

    except Exception as e:

        print(f"WebSocket Error: {e}")

    finally:

        cap.release()

        try:
            await websocket.close()
        except:
            pass