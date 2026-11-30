

from ai_engine.audio_preprocessor import validate_audio
from ai_engine.audio_normalizer import normalize_audio


def analyze_audio(file_path, language="auto"):

    # Step 1: Validate audio
    validation = validate_audio(file_path)

    if not validation["valid"]:
        return {
            "status": "failed",
            "risk_level": "not_assessed",
            "message": validation["message"]
        }

    # Step 2: Normalize audio
    normalization = normalize_audio(file_path)

    if not normalization["success"]:
        return {
            "status": "failed",
            "risk_level": "not_assessed",
            "message": normalization["message"]
        }

    # Step 3: Prepare result
    return {
        "analysis_mode": "demo",
        "status": "completed",
        "transcription": None,
        "detected_language": language,
        "threat_detected": None,
        "abusive_language_detected": None,
        "risk_level": "not_assessed",

        "audio_metadata": {
            "duration_seconds": validation["duration_seconds"],
            "sample_rate": validation["sample_rate"],
            "channels": validation["channels"],
            "format": validation["format"],
            "subtype": validation["subtype"]
        },

        "normalization": normalization,
        "message": "Audio validation and normalization completed. AI model integration is pending."
    }
