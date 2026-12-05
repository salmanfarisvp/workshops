# Facilitator Checklist

What to prepare so the day runs smoothly. Participants get their own list in [Before You Arrive](docs/before-you-arrive.mdx).

## A week before

- [ ] Send participants the **Before You Arrive** page: App Lab installed, Arduino + Edge Impulse accounts confirmed.
- [ ] Tell participants to have their **phone hotspot** ready (see Network).
- [ ] Check every hub's power adapter gives enough power (USB-C PD, 15 W or more). A weak adapter makes the board restart when the camera is plugged in.

## Prepare every board (the day before)

- [ ] **Update the board** to the latest image in App Lab. The docs tell participants not to update during the session.
- [ ] Give each board a **unique name** (for example `unoq-01` … `unoq-30`) and a **password**, and stick a label with both on the board. In Session 2 everyone picks their board from one shared list.
- [ ] **Run each App once** on every board on the Network connection: *Detect Objects on Camera* and `rps-color-light` (with a trained rock-paper-scissors model, so you see the RGB LED change). The first run of a Brick can download what it needs, and 30 boards doing that at once on venue Wi-Fi is slow.

## Network

The one rule: each participant's **UNO Q and laptop are on the same network**.

- **Recommended:** each participant uses their **phone hotspot**. Few devices per network, so boards are easy to find and the room's Wi-Fi isn't overloaded.
- **Fallback:** the workshop network, SSID `UNOQ`, password `arduinounoq`. Run it on your own router with internet, no captive portal (the board can't log in to one) and no client isolation (the laptop must see the board).
- [ ] Put both options on the screen from the start.

## Fallbacks

- [ ] The **public rock-paper-scissors project** (https://studio.edgeimpulse.com/public/903134/live) is still public and clones. Training it unchanged is the fallback for anyone stuck.
- [ ] Clone it yourself and time a **YOLO-Pro medium** training run on a free account, with about 30 extra photos. Medium trains slower than nano: if it's too slow with 30 people, switch the docs to nano or lower the epochs.
- [ ] Have **FOMO** as a backup learning block, tested once: it trains from the same boxes.
- [ ] Spare data cables, cameras and a spare prepared board.

## During the day

- At the end of each session, ask everyone to finish the **Your Turn** checklist and raise a hand when done. Helpers go to the hands that stay down.
- Session 1 usually runs long. Recover the time from the Session 4 challenges, not from Session 3 (training).
- Point people to the **Troubleshooting** page before helping one-to-one.
