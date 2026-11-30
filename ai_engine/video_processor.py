
import cv2
import os


def process_video(file_path):

    if not os.path.exists(file_path):
        return {
            "success": False,
            "message": "Video file not found"
        }

    video = cv2.VideoCapture(file_path)

    if not video.isOpened():
        return {
            "success": False,
            "message": "Unable to open video file"
        }

    try:
        frame_count = int(
            video.get(cv2.CAP_PROP_FRAME_COUNT)
        )

        fps = video.get(cv2.CAP_PROP_FPS)

        width = int(
            video.get(cv2.CAP_PROP_FRAME_WIDTH)
        )

        height = int(
            video.get(cv2.CAP_PROP_FRAME_HEIGHT)
        )

        duration = (
            frame_count / fps if fps > 0 else 0
        )

        return {
            "success": True,
            "video_metadata": {
                "total_frames": frame_count,
                "fps": round(fps, 2),
                "width": width,
                "height": height,
                "duration_seconds": round(duration, 2)
            },
            "message": "Video processing successful"
        }

    finally:
        video.release()
