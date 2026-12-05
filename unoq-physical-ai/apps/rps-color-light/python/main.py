from arduino.app_utils import App, Bridge
from arduino.app_bricks.web_ui import WebUI
from arduino.app_bricks.video_objectdetection import VideoObjectDetection
from datetime import datetime, UTC
import json
import threading
import time

ui = WebUI()

# The model is chosen in the Video Object Detection Brick (Brick Configuration).
detection_stream = VideoObjectDetection(confidence=0.6, debounce_sec=0.0)

# Each gesture has a number the sketch understands: 0 = LED off.
COLORS = {"rock": 1, "paper": 2, "scissors": 3}   # 1 red, 2 green, 3 blue

STABLE_FRAMES = 3       # same gesture this many times in a row before the colour changes
OFF_AFTER_SEC = 1.0     # LED off when nothing is seen for this long

lock = threading.Lock()  # the camera callback and the off-timer both change the LED
current = None          # gesture the LED shows now
candidate = None        # gesture we are counting
count = 0
last_seen = 0.0


def set_color(gesture):
    """Tell the sketch which colour to show, only when it changes."""
    global current
    with lock:
        if gesture == current:
            return
        current = gesture
        print(f"LED: {gesture or 'off'}")
        Bridge.call("set_color", COLORS.get(gesture, 0))


def confidence_of(value):
    """The Brick may give a number, a dict, or a list of dicts per label."""
    if isinstance(value, dict):
        return value.get("confidence", 0.0)
    if isinstance(value, list):
        return max((d.get("confidence", 0.0) for d in value if isinstance(d, dict)), default=0.0)
    return float(value)


def on_detections(detections: dict):
    global candidate, count, last_seen
    if not detections:
        return

    # Keep only our three labels, with their best confidence
    found = {}
    for label, value in detections.items():
        label = label.lower()
        if label in COLORS:
            found[label] = confidence_of(value)
    if not found:
        return

    # Two gestures in view? Use the one the model is most sure about.
    best = max(found, key=found.get)
    last_seen = time.monotonic()

    # Change colour only after the same gesture is seen a few times in a row
    if best == candidate:
        count += 1
    else:
        candidate, count = best, 1
    if count >= STABLE_FRAMES:
        set_color(best)

    # Show the results on the web page
    entries = [{
        "content": label,
        "confidence": conf,
        "timestamp": datetime.now(UTC).isoformat(),
    } for label, conf in found.items()]
    ui.send_message("classifications", message=json.dumps(entries))


def turn_off_when_empty():
    """The Brick only reports when it sees something, so check for silence here."""
    global candidate, count
    while True:
        if current and time.monotonic() - last_seen > OFF_AFTER_SEC:
            candidate, count = None, 0
            set_color(None)
        time.sleep(0.2)


def on_override_threshold(sid, threshold):
    detection_stream.override_threshold(threshold)


ui.on_message("override_th", on_override_threshold)
detection_stream.on_detect_all(on_detections)
threading.Thread(target=turn_off_when_empty, daemon=True).start()

App.run()
