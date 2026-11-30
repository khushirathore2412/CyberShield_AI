
from fastapi import APIRouter, UploadFile, File, Form, HTTPException

from ai_engine.audio_pipeline import analyze_audio
from reports.report_generator import generate_audio_report
from reports.voice_result import generate_voice_result

import tempfile
import os

router = APIRouter()


@router.post("/analyze")
async def analyze_audio_api(
    file: UploadFile = File(...),
    language: str = Form("auto")
):

    # Step 1: Check file extension
    allowed_extensions = [".mp3", ".wav", ".m4a"]

    filename = file.filename or ""
    extension = os.path.splitext(filename)[1].lower()

    if extension not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Unsupported audio format"
        )

    # Step 2: Read audio file
    audio_data = await file.read()

    if not audio_data:
        raise HTTPException(
            status_code=400,
            detail="Audio file is empty"
        )

    # Step 3: Check file size
    if len(audio_data) > 25 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 25 MB"
        )

    temp_path = None

    try:
        # Step 4: Create temporary audio file
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=extension
        ) as temp_file:

            temp_file.write(audio_data)
            temp_path = temp_file.name

        # Step 5: Analyze audio
        ai_result = analyze_audio(
            file_path=temp_path,
            language=language
        )

        # Step 6: Generate voice result
        voice_result = generate_voice_result(ai_result)

        # Step 7: Generate final report
        report = generate_audio_report(
            filename=filename,
            ai_result=ai_result
        )

        report["voice_result"] = voice_result

        return report

    finally:
        # Step 8: Delete temporary file
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
