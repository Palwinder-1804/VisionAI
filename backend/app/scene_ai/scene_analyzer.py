from app.ai_assistant.ollama_service import (
    OllamaService
)

ollama_service = OllamaService()


class SceneAnalyzer:

    def analyze_scene(
        self,
        detections,
        ocr_text
    ):

        detected_objects = ", ".join([
            d["class_name"]
            for d in detections
        ])

        extracted_text = ", ".join(
            ocr_text
        )

        prompt = f"""
        Analyze this environment.

        Objects Detected:
        {detected_objects}

        OCR Text:
        {extracted_text}

        Explain:
        1. Environment type
        2. Possible activity
        3. Productivity analysis
        4. Safety concerns
        5. Recommendations

        Keep response concise.
        """

        try:

            response = (
                ollama_service.analyze_scene(
                    prompt
                )
            )

            return response

        except Exception as e:

            return (
                f"Scene analysis unavailable: {e}"
            )