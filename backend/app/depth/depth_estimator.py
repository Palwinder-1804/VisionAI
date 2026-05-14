import torch

class DepthEstimator:

    def estimate_depth(self, detections):

        for detection in detections:

            x1, y1, x2, y2 = detection["bbox"]

            width = x2 - x1

            estimated_distance = round(
                1000 / (width + 1),
                2
            )

            detection["distance"] = (
                f"{estimated_distance} cm"
            )

        return detections