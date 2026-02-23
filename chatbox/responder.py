def generate_response(emotion):
    responses = {
        "sadness": "I'm really sorry you're feeling this way. Want to talk about it?",
        "joy": "I'm glad you're feeling good! What made your day better?",
        "anger": "It sounds like something upset you. I'm here to listen.",
        "fear": "That sounds scary. You're not alone—tell me more.",
        "neutral": "I'm here with you. What's on your mind?",
        "surprise": "That sounds unexpected. What happened?",
        "disgust": "That sounds uncomfortable. Want to explain what happened?"
    }

    return responses.get(
        emotion,
        "I'm here to support you. Tell me more."
    )
