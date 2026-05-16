def detect_issue(user_message):

    text = user_message.lower().strip()

    anxiety_words = [
        "worried", "anxious", "panic", "future",
        "exam", "nervous", "scared", "overthinking", "stress"
    ]

    depression_words = [
        "useless", "worthless", "burden", "hopeless",
        "empty", "nothing excites", "tired of life", "sad"
    ]

    anger_words = [
        "angry", "furious", "rage", "hate",
        "annoyed", "irritated"
    ]

    crisis_words = [
        "end my life", "kill myself", "suicide",
        "don't want to live", "no reason to live"
    ]

    greetings = [
        "hi",
        "hello",
        "hey",
        "hii",
        "good morning",
        "good evening"
    ]

    positive_words = [
        "happy", "good", "great", "awesome",
        "excited", "peaceful", "calm", "joy"
    ]

    # Greeting detection
    if text in greetings:
        return "greeting"

    # Crisis detection
    if any(word in text for word in crisis_words):
        return "crisis"

    # Depression detection
    if any(word in text for word in depression_words):
        return "depression"

    # Anger detection
    if any(word in text for word in anger_words):
        return "anger"

    # Anxiety detection
    if any(word in text for word in anxiety_words):
        return "anxiety"

    # Positive emotion detection
    if any(word in text for word in positive_words):
        return "positive"

    # Default fallback
    return "general"