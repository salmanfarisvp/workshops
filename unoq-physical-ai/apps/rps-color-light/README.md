# ✂️ Rock Paper Scissors Light

Show ✊ rock, ✋ paper or ✌️ scissors to the camera. The UNO Q finds your hand with **your own Edge Impulse object detection model**, and the RGB LED on the board turns red, green or blue. Everything runs **on the board**: no video goes to the cloud.

| Gesture | Label | RGB LED |
|---|---|---|
| ✊ | `rock` | 🔴 Red |
| ✋ | `paper` | 🟢 Green |
| ✌️ | `scissors` | 🔵 Blue |
| no hand for 1 s | | off |

---

## Part of the UNO Q Physical AI Workshop

This App is used in **Session 3 (Train Your Own Model)** and **Session 4 (Make It Act)** of the one-day UNO Q Physical AI Workshop by Salman Faris.

- Workshop guide: [salmanfarisvp.com/workshops/unoq-physical-ai](https://salmanfarisvp.com/workshops/unoq-physical-ai)
- Edge Impulse starter project: [Rock Paper Scissors (public)](https://studio.edgeimpulse.com/public/903134/live)
- Based on: [edgeimpulse/example-rock-paper-scissors-uno-q](https://github.com/edgeimpulse/example-rock-paper-scissors-uno-q), turned from a game into an RGB light

---

## What You Need

- Arduino UNO Q, on Wi-Fi (same network as your laptop)
- USB camera, on a powered USB-C hub connected to the UNO Q
- Arduino App Lab, with an Arduino account and an Edge Impulse account

## How to Use It

1. **Train a model.** Clone the [public project](https://studio.edgeimpulse.com/public/903134/live) in Edge Impulse, add your own photos of rock, paper and scissors, draw boxes around the hands, and train it (**YOLO-Pro, medium**). The labels must be `rock`, `paper` and `scissors`.
2. **Import this App.** In App Lab: **Apps** → arrow on **Create new App** → **Import or install App** → select `rps-color-light.zip`.
3. **Select your model.** Click the **Video Object Detection** Brick → **AI Models** → connect to Edge Impulse → **Download** your model. Then open **Brick Configuration**, select it, and click **Save**.
4. **Run.** Click **Run**, open the web page link, and show a gesture to the camera.

The web page shows the camera with boxes, the latest results, and the LED's current colour.

---

## How It Works

```
  Camera  →  Your model (Linux side)  →  Python picks the gesture  →  Bridge  →  sketch  →  RGB LED
```

### `python/main.py`

- The **Video Object Detection** Brick runs your model on every camera frame and calls `on_detections` with what it found.
- If more than one gesture is in view, Python uses the one the model is **most sure about**.
- The colour changes only after the **same gesture is seen 3 frames in a row** (`STABLE_FRAMES`), so the LED doesn't flicker.
- The LED turns **off** when no hand is seen for 1 second (`OFF_AFTER_SEC`).
- Python calls `set_color` in the sketch over the **Bridge**, and only when the colour changes: `0` off, `1` rock, `2` paper, `3` scissors.

### `sketch/sketch.ino`

- `set_color` switches RGB LED 3 on the board: pins `LED3_R`, `LED3_G` and `LED3_B`.
- These LEDs are **active low**: `LOW` turns a colour on, `HIGH` turns it off.

### Settings to try

| Where | Setting | Default | What it does |
|---|---|---|---|
| `main.py` | `confidence` | `0.6` | Ignore detections the model is less sure about. Also on the web page slider. |
| `main.py` | `STABLE_FRAMES` | `3` | Lower: faster, may flicker. Higher: steadier, slower. |
| `main.py` | `OFF_AFTER_SEC` | `1.0` | How long the colour stays after your hand is gone. |
| `main.py` | `COLORS` | rock 1, paper 2, scissors 3 | Which gesture sends which number. |
| `sketch.ino` | `set_color` | red, green, blue | Which pins light up for each number. Turn on two pins to mix colours. |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| The page shows `person`, `cup`… not rock / paper / scissors | The Brick still uses the default model. Select **your** model in **Brick Configuration** and click **Save**. |
| Boxes appear but the LED doesn't change | Your labels must be exactly `rock`, `paper` and `scissors`, or change `COLORS` in `main.py` to match. |
| The colour flickers | Add more photos of the gestures that get mixed up and train again, or raise `STABLE_FRAMES`. |
| `Bridge call failed` in the Console | The sketch is still starting. It retries by itself on the next frame. |
