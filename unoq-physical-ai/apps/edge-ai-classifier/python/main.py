from arduino.app_utils import App
from arduino.app_bricks.web_ui import WebUI
from arduino.app_bricks.video_imageclassification import VideoImageClassification
from datetime import datetime, UTC
import json

ui = WebUI()

# The model is chosen in the Video Image Classification Brick (Brick Configuration).
detection_stream = VideoImageClassification(confidence=0.5, debounce_sec=0.5)


def on_override_threshold(sid, threshold):
    detection_stream.override_threshold(threshold)


ui.on_message("override_th", on_override_threshold)


def send_detections_to_ui(classifications: dict):
    """Show every result (label + confidence) on the web page."""
    if not classifications:
        return
    entries = []
    for label, confidence in classifications.items():
        print(f"{label}: {confidence:.2f}")
        entries.append({
            "content": label,
            "confidence": confidence,
            "timestamp": datetime.now(UTC).isoformat(),
        })
    ui.send_message("classifications", message=json.dumps(entries))


detection_stream.on_detect_all(send_detections_to_ui)

App.run()
