from ai_engine.detection.threat_detector import detect_threat

text = "This message contains phishing activity"

result = detect_threat(text)

print("Input Text:", text)
print("Detection Result:", result)
