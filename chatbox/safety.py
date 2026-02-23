CRISIS_KEYWORDS = [
    "suicide",
    "kill myself",
    "end my life",
    "self harm",
    "cut myself",
    "i want to die",
    "no reason to live",
    "hopeless"
]


def check_crisis(text):
    """
    Check if user text contains crisis indicators
    """
    text = text.lower()
    return any(keyword in text for keyword in CRISIS_KEYWORDS)


def crisis_response():
    """
    Emergency safe response
    """
    return (
        "🚨 I'm really sorry that you're feeling this way.\n\n"
        "You are **not alone**, and help is available right now.\n\n"
        "🇮🇳 **India Helplines:**\n"
        "• **KIRAN (24x7): 1800-599-0019**\n"
        "• **AASRA: +91-9820466726**\n\n"
        "If you're in immediate danger, please contact local emergency services.\n\n"
        "Would you like to talk about what's making you feel this way?"
    )
