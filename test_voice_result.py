
from reports.voice_result import generate_voice_result

# Sample AI result for testing
sample_result = {
    "status": "completed",
    "analysis_mode": "demo",
    "audio_metadata": {
        "duration_seconds": 3.0,
        "sample_rate": 44100,
        "channels": 1,
        "format": "WAV"
    }
}

result = generate_voice_result(sample_result)

print("\n===== CYBERSHIELD AI VOICE RESULT =====")
print(result)
