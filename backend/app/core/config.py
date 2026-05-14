from pathlib import Path

from pydantic_settings import BaseSettings


def _resolve_yolo_path(model_path: str) -> str:
    path = Path(model_path)
    if path.is_file():
        return str(path.resolve())
    repo_root = Path(__file__).resolve().parents[3]
    candidate = repo_root / model_path
    if candidate.is_file():
        return str(candidate)
    return model_path


class Settings(BaseSettings):
    APP_NAME: str = "VisionMate AI"

    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "phi3:mini"

    YOLO_MODEL: str = "yolov8n.pt"

    DEVICE: str = "cpu"

    class Config:
        env_file = ".env"

    def model_post_init(self, __context):
        object.__setattr__(
            self,
            "YOLO_MODEL",
            _resolve_yolo_path(self.YOLO_MODEL),
        )


settings = Settings()