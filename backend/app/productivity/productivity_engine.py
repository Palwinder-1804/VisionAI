class ProductivityEngine:

    def calculate_score(
        self,
        detections
    ):

        score = 50

        detected_objects = [
            d["class_name"]
            for d in detections
        ]

        if "laptop" in detected_objects:
            score += 20

        if "book" in detected_objects:
            score += 20

        if "cell phone" in detected_objects:
            score -= 25

        if "person" not in detected_objects:
            score -= 30

        score = max(
            0,
            min(score, 100)
        )

        return score