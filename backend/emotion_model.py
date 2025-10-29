def detect_emotion(text):
    text = text.lower()
    if "happy" in text or "love" in text:
        return "happy"
    elif "sad" in text or "cry" in text:
        return "sad"
    elif "angry" in text or "mad" in text:
        return "angry"
    else:
        return "neutral"
