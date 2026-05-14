# VisionMate AI (VisionAI)

Real-time computer vision assistant with a **FastAPI** backend and **Streamlit** UI. The browser camera feed is processed over **WebRTC** (`streamlit-webrtc`); each sampled frame is sent to the API for YOLO detection, optional OCR, gestures, distance-style estimates, alerts, and periodic scene analysis via **Ollama**.

---

## Features

### Live vision and analytics

- **WebRTC camera stream** in the browser with STUN (`stun:stun.l.google.com:19302`) for more reliable peer connectivity.
- **YOLOv8 (Ultralytics)** object detection with class names, confidence scores, and bounding boxes drawn on the video.
- **Pseudo distance per object** from bounding-box width (rough “cm” label for relative depth, not true metric depth).
- **MediaPipe Hands** gesture hint (“Hand Detected” / “No Gesture”) on each processed frame.
- **Heuristic alerts** (for example crowded scene, phone distraction) from detection counts.
- **Throttled HTTP inference** on the client so the stream stays smooth while the backend does heavier work.

### OCR and text

- **PaddleOCR** on downscaled frames on a timer (see `FrameProcessor` in the backend) so text in the scene can appear in the dashboard without blocking every video frame.
- Standalone API: `POST /ocr/extract` (multipart image) returns `ocr_text` lines.

### Scene intelligence (LLM)

- **Ollama**-powered short scene write-ups from detected objects plus recent OCR text, refreshed on an interval so the live path stays responsive.
- Standalone API: `POST /scene/analyze` returns `scene_analysis`, `ocr_text`, and `detections` for a single upload.

### Productivity and recommendations (UI)

- **Productivity score**, **attention status**, and **session** label derived from detections and alerts (heuristics in `FrameProcessor`).
- **Recommendation** line tied to alerts or the tail of the latest scene analysis when available.

### AI chat

- Sidebar **AI Assistant** posts to `POST /ai/chat` and uses the same Ollama client as scene analysis (`OLLAMA_MODEL`, `OLLAMA_BASE_URL` in `.env`).

### Charts and tables

- **Plotly** bar chart of object counts (`analytics`).
- **Detection table** with object, confidence, optional track/distance fields.
- **FPS** estimate from recent detection round-trip time.

### Optional WebSocket stream

- `WebSocket /ws/live` can push encoded frames from a server-side camera (see `websocket_stream` route and `StreamProcessor`). This path is separate from the main Streamlit WebRTC + REST flow.

### REST API surface (summary)

| Method | Path | Description |
|--------|------|-------------|
| POST | `/detection/detect` | Full pipeline: detections, depth labels, counts, analytics, alerts, gesture, OCR (throttled), scene (throttled), productivity fields. |
| POST | `/ai/chat` | JSON `{ "prompt": "..." }` → `{ "response": "..." }`. |
| POST | `/ocr/extract` | Image file → `{ "ocr_text": [...] }`. |
| POST | `/scene/analyze` | Image → scene + OCR + detections snapshot. |
| POST | `/analytics/summary` | Image → counts, analytics, productivity, attention, alerts. |
| POST | `/alerts/evaluate` | Image → alerts + detections. |
| POST | `/gestures/detect` | Image → `{ "gesture": { ... } }`. |
| GET | `/` | API health message. |
| WebSocket | `/ws/live` | Live server camera stream (optional). |

---

## Repository layout

- **`backend/app`** — FastAPI app, detection, OCR, gestures, depth helper, scene analyzer, frame pipeline, routes.
- **`frontend/`** — Streamlit entrypoint `app.py`, components, styles, `app_processor.py` (frame encode + REST + overlay), `shared_state.py` (thread-safe latest results for the dashboard).

---

## Prerequisites

- Python **3.11+** (project uses 3.12 in Docker).
- **PyTorch / Ultralytics** (see root `requirements.txt`).
- **Ollama** running locally (or reachable URL) with your chat/scene model pulled, e.g. `ollama pull phi3:mini`.
- **YOLO weights** — set `YOLO_MODEL` in `.env` (default `yolov8n.pt`). The backend resolves paths relative to the **repository root** when the file is not found from the current working directory.
- **PaddleOCR** pulls its own models on first use (can be slow and disk-heavy).

---

## Setup

1. Create a virtual environment and install dependencies from the **repository root**:

   ```bash
   pip install -r requirements.txt
   ```

2. Copy or edit **`.env`** (see keys below).

3. Start the **API** from the `backend` directory so imports resolve:

   ```bash
   cd backend
   uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

4. Start the **Streamlit** UI from `frontend`:

   ```bash
   cd frontend
   streamlit run app.py
   ```

5. Open the Streamlit URL, allow the camera, and keep the backend running on port **8000** (the frontend posts to `http://127.0.0.1:8000` by default).

---

## Environment variables (`.env`)

| Variable | Purpose |
|----------|---------|
| `YOLO_MODEL` | Ultralytics weights path or filename (e.g. `yolov8n.pt`). |
| `DEVICE` | `cpu` or `cuda` for inference where supported. |
| `OLLAMA_BASE_URL` | Ollama server URL (default `http://localhost:11434`). |
| `OLLAMA_MODEL` | Model tag for chat and scene analysis. |
| `MONGO_URI` / `DATABASE_NAME` | Used by optional logging paths in streaming code if enabled. |

---

## Development notes

- The **single shared** `shared_frame_processor` instance keeps one YOLO model loaded for `/detection/detect` and related routes that reuse it.
- OCR and scene LLM calls are **time-throttled** inside `FrameProcessor` to protect real-time behavior.
- Placeholder modules, duplicate small requirement files, empty Streamlit `pages/` stubs, and a duplicate `yolov8n.pt` under `backend/` were removed to reduce clutter; use **one** weight file (typically at repo root) unless you intentionally mirror models under `backend/models/`.

---

## License

Add your license here if applicable.
