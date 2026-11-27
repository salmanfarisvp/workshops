from arduino.app_utils import App, Bridge
from arduino.app_bricks.web_ui import WebUI
from arduino.app_bricks.video_imageclassification import VideoImageClassification
from datetime import datetime, UTC
import json

ui = WebUI()

# The model is chosen in the Video Image Classification Brick (Brick Configuration).
detection_stream = VideoImageClassification(confidence=0.5, debounce_sec=0.5)

# Classes that mean "nothing to see". Everything else turns the LED on.
BACKGROUND_LABELS = {"background", "non person"}

led_on = False


def set_led(on: bool):
    """Tell the Arduino sketch to switch the LED, only when the state changes."""
    global led_on
    if on == led_on:
        return
    led_on = on
    print("LED ON" if on else "LED OFF")
    Bridge.call("control_led", 1 if on else 0)


def on_override_threshold(sid, threshold):
    detection_stream.override_threshold(threshold)


ui.on_message("override_th", on_override_threshold)


def on_results(classifications: dict):
    if not classifications:
        set_led(False)
        return

    # ---- ALERT: anything that is not background turns the LED on ----
    found = [label for label in classifications if label.lower() not in BACKGROUND_LABELS]
    set_led(len(found) > 0)

    # ---- show results on the web page ----
    entries = []
    for label, confidence in classifications.items():
        entries.append({
            "content": label,
            "confidence": confidence,
            "timestamp": datetime.now(UTC).isoformat(),
        })
    ui.send_message("classifications", message=json.dumps(entries))


detection_stream.on_detect_all(on_results)

App.run()
