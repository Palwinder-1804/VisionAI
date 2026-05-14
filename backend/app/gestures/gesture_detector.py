import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    static_image_mode=True,
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

class GestureDetector:

    def detect_gesture(self, frame):

        rgb_frame = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = hands.process(
            rgb_frame
        )

        if results.multi_hand_landmarks:

            return {
                "gesture": "Hand Detected"
            }

        return {
            "gesture": "No Gesture"
        }