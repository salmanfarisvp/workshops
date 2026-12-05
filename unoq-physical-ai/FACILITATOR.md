# Facilitator Checklist

What to prepare so the day runs smoothly. Participants get their own list in [Before You Arrive](docs/before-you-arrive.mdx).

## A week before

- [ ] Send participants the **Before You Arrive** page: App Lab installed, Arduino + Edge Impulse + Telegram accounts confirmed.
- [ ] Confirm the venue lets you bring your **own Wi-Fi router** (see below).
- [ ] Check every hub's power adapter gives enough power (USB-C PD, 15 W or more). A weak adapter makes the board restart when the camera is plugged in.

## Prepare every board (the day before)

- [ ] **Update the board** to the latest image in App Lab. The docs tell participants not to update during the session.
- [ ] Give each board a **unique name** (for example `unoq-01` … `unoq-30`) and a **password**, and stick a label with both on the board. In Session 2 everyone picks their board from one shared list.
- [ ] Join each board to the **workshop Wi-Fi**.
- [ ] **Run each App once** on every board in Setup B: *Detect Objects on Camera*, `edge-ai-classifier`, `edge-ai-led-alert`, `intruder-alert-via-telegram`. The first run of a Brick can download what it needs, and 30 boards doing that at once on venue Wi-Fi is slow.

## Network

- [ ] Use a dedicated router or access point, not the venue's network. Venue Wi-Fi often has a captive portal (the board can't log in) or client isolation (the laptop can't see the board).
- [ ] It must have internet (Edge Impulse, model download, Telegram).
- [ ] Put the Wi-Fi name and password on the screen from the start.

## Fallbacks

- [ ] A **public Edge Impulse project** (for example `cup` / `background`) participants can clone if their training fails. Add its link to Session 4's "Model not working?" tip.
- [ ] Spare data cables, cameras and a spare prepared board.
- [ ] The default `person-classification` model works for Sessions 4–6 without training: point stuck participants to it.

## During the day

- At the end of each session, ask everyone to finish the **Your Turn** checklist and raise a hand when done. Helpers go to the hands that stay down.
- Session 1 usually runs long. Recover the time from the Session 5 challenges, not from Session 4.
- Point people to the **Troubleshooting** page before helping one-to-one.
