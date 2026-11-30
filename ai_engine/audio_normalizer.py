
import numpy as np
import soundfile as sf


def normalize_audio(file_path):

    try:
        audio, sample_rate = sf.read(file_path)

        # Convert stereo audio to mono
        if audio.ndim == 2:
            audio = np.mean(audio, axis=1)

        # Normalize audio level safely
        max_value = np.max(np.abs(audio))

        if max_value > 0:
            audio = audio / max_value

        return {
            "success": True,
            "sample_rate": sample_rate,
            "channels": 1,
            "audio_samples": len(audio),
            "message": "Audio normalization successful"
        }

    except Exception as error:
        return {
            "success": False,
            "message": str(error)
        }
