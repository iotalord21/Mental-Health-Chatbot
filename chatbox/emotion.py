from transformers import pipeline

# Load model once
_emotion_model = None


def load_emotion_model():
    global _emotion_model
    if _emotion_model is None:
        _emotion_model = pipeline(
            "text-classification",
            model="j-hartmann/emotion-english-distilroberta-base"
        )
    return _emotion_model


def detect_emotion(text):
    """
    Detect emotion and confidence from text
    """
    model = load_emotion_model()
    result = model(text)[0]

    return {
        "emotion": result["label"].lower(),
        "confidence": result["score"]
    }
