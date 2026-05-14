class AlertEngine:

    def generate_alerts(
        self,
        detections
    ):

        alerts = []

        persons = len([
            d for d in detections
            if d["class_name"] == "person"
        ])

        phones = len([
            d for d in detections
            if d["class_name"] == "cell phone"
        ])

        if persons > 5:

            alerts.append(
                "Crowded environment detected"
            )

        if phones > 0:

            alerts.append(
                "Phone distraction detected"
            )

        return alerts