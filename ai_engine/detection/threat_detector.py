def detect_threat(text):

    suspicious_keywords = [
        "phishing",
        "malware",
        "unauthorized",
        "suspicious",
        "cyber attack",
        "फिशिंग",
        "धोखाधड़ी",
        "ओटीपी",
        "खाता बंद",
        "इनाम",
        "लॉटरी",
        "संदिग्ध"
    ]

    if not text:
        return "No text received"

    for word in suspicious_keywords:
        if word in text.lower():
            return "Suspicious Activity Detected"

    return "No Suspicious Activity Found"