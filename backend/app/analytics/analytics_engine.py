class AnalyticsEngine:

    def generate_statistics(
        self,
        detections
    ):

        stats = {}

        for detection in detections:

            label = detection["class_name"]

            stats[label] = (
                stats.get(label, 0) + 1
            )

        return stats