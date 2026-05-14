class AttentionAnalyzer:

    def analyze_attention(
        self,
        detections
    ):

        detected_objects = [
            d["class_name"]
            for d in detections
        ]

        if "person" not in detected_objects:

            return (
                "User Absent"
            )

        if "cell phone" in detected_objects:

            return (
                "Distracted"
            )

        if (
            "laptop" in detected_objects
            or
            "book" in detected_objects
        ):

            return (
                "Focused"
            )

        return "Neutral"