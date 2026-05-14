def build_scene_prompt(counts):

    objects = "\n".join([
        f"- {key}: {value}"
        for key, value in counts.items()
    ])

    prompt = f"""
    Analyze this scene.

    Detected objects:
    {objects}

    Explain:
    1. What is happening
    2. Environment type
    3. Possible user activity
    4. Safety concerns
    5. Recommendations
    """

    return prompt