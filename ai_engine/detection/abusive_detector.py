def detect_abuse(text):
    abusive_keywords = [
        "abuse", "stupid", "idiot", "hate you",
        "kill", "threaten", "harass",
        "गाली", "बेवकूफ", "धमकी", "नफरत", "परेशान"
    ]

    if not text:
        return "No text received"

    for word in abusive_keywords:
        if word in text.lower():
            return "Abusive Language Detected"

    return "No Abusive Language Found"
