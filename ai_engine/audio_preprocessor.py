
import os
import soundfile as sf


def validate_audio(file_path):

    if not os.path.exists(file_path):
        return {
            "valid": False,
            "message": "Audio file not found"
        }

    try:
        info = sf.info(file_path)

        return {
            "valid": True,
            "message": "Audio validation successful",
            "duration_seconds": round(info.duration, 2),
            "sample_rate": info.samplerate,
            "channels": info.channels,
            "format": info.format,
            "subtype": info.subtype
        }

    except Exception as error:
        return {
            "valid": False,
            "message": f"Invalid audio file: {str(error)}"
        }
