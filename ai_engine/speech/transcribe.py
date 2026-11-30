import speech_recognition as sr
from ai_engine.language.processor import process_text
from ai_engine.detection.threat_detector import detect_threat
from ai_engine.detection.abusive_detector import detect_abuse

def transcribe_audio(audio):
    recognizer = sr.Recognizer()
    texts = []

    for lang in ["en-IN", "hi-IN"]:
        try:
            texts.append(recognizer.recognize_google(audio, language=lang))
        except sr.UnknownValueError:
            continue
        except sr.RequestError as e:
            print("API Error:", e)
            return None

    if not texts:
        print("Could not understand audio.")
        return None
    
    text = texts[0]
    print("You said:", text)
    combined = " ".join(texts)
    processed_text = process_text(combined)
    result = detect_threat(processed_text)
    print("Detection Result;", result)
    abuse_result = detect_abuse(processed_text)
    print("Abuse Result:", abuse_result)
    return process_text(text)


def transcribe_microphone():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            print("Listening...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=8
            )

        return transcribe_audio(audio)

    except sr.WaitTimeoutError:
        print("No speech detected.")
        return None

    except OSError as e:
        print("Microphone Error:", e)
        return None


if __name__ == "__main__":
    result = transcribe_microphone()
    print("Final Result:", result)
