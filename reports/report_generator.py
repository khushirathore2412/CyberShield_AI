from datetime import datetime, timezone
import uuid

def generate_audio_report(filename, ai_result):

    report = {
        "report_id": str(uuid.uuid4()),

        "module": "audio_analysis",

        "filename": filename,

        "status": "completed",

        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),

        "analysis": ai_result
    }

    return report
