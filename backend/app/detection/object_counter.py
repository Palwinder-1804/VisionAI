from collections import Counter

class ObjectCounter:

    def count_objects(self, detections):

        labels = [
            detection["class_name"]
            for detection in detections
        ]

        return dict(Counter(labels))