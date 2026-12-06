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
OFF_AFTER_SEC = 1.0     # LED off when no hand is seen for this long

lock = threading.RLock()  # the camera callback and the off-timer share the state below
current = None            # gesture the LED shows now (None = off)
candidate = None          # gesture we are counting
count = 0                 # how many times in a row we've seen it
last_seen = 0.0           # when we last saw a gesture


def set_color(gesture):
    """Tell the sketch which colour to show, only when it changes."""
    global current
    with lock:
        if gesture == current:
            return
        try:
            Bridge.call("set_color", COLORS.get(gesture, 0))
        except Exception as e:
            # The sketch may still be starting: keep the old state and try again next frame.
            print(f"Bridge call failed: {e}")
            return
        current = gesture
        print(f"LED: {gesture or 'off'}")
        ui.send_message("led", message=gesture or "off")


def confidence_of(value):
    """The Brick may give a number, a dict, or a list of dicts per label."""
    try:
        if isinstance(value, dict):
            return float(value.get("confidence", 0.0))
        if isinstance(value, list):
            return max((float(d.get("confidence", 0.0)) for d in value if isinstance(d, dict)), default=0.0)
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def on_detections(detections: dict):
    global candidate, count, last_seen
    if not detections:
        return

    # Every label the model found, with its best confidence
    found = {label.lower(): confidence_of(value) for label, value in detections.items()}

    # Show all results on the web page (a wrong model shows up here as "person", "cup"…)
    entries = [{
        "content": label,
        "confidence": conf,
        "timestamp": datetime.now(UTC).isoformat(),
    } for label, conf in found.items()]
    ui.send_message("classifications", message=json.dumps(entries))

    # Keep only rock, paper and scissors
    gestures = {label: conf for label, conf in found.items() if label in COLORS}
    if not gestures:
        return

    # Two gestures in view? Use the one the model is most sure about.
    best = max(gestures, key=gestures.get)

    with lock:
        last_seen = time.monotonic()
        # Change colour only after the same gesture is seen a few times in a row
        if best == candidate:
            count += 1
        else:
            candidate, count = best, 1
        if count >= STABLE_FRAMES:
            set_color(best)


def turn_off_when_empty():
    """The Brick only reports when it sees something, so watch for silence here."""
    global candidate, count
    while True:
        with lock:
            if time.monotonic() - last_seen > OFF_AFTER_SEC:
                candidate, count = None, 0
                set_color(None)
        time.sleep(0.2)


def on_override_threshold(sid, threshold):
    try:
        detection_stream.override_threshold(threshold)
    except Exception as e:
        print(f"Could not change the confidence threshold: {e}")


ui.on_message("override_th", on_override_threshold)
detection_stream.on_detect_all(on_detections)
threading.Thread(target=turn_off_when_empty, daemon=True).start()

App.run()
