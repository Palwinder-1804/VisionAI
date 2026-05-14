class RecommendationEngine:

    def generate_recommendation(
        self,
        productivity_score,
        attention_status
    ):

        if productivity_score >= 80:

            return (
                "Excellent productivity level."
            )

        if attention_status == "Distracted":

            return (
                "Reduce phone usage to improve focus."
            )

        if attention_status == "User Absent":

            return (
                "No active study session detected."
            )

        return (
            "Maintain consistent focus."
        )