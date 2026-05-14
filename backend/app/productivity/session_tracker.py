import time

class SessionTracker:

    def __init__(self):

        self.start_time = time.time()

    def get_session_duration(self):

        elapsed = int(
            time.time()
            -
            self.start_time
        )

        minutes = elapsed // 60

        seconds = elapsed % 60

        return (
            f"{minutes}m {seconds}s"
        )