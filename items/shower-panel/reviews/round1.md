# Review round 1: shower-panel

Looked at: no pictures yet, judged from the script and the GLB; `scripts/build.py`; `shower-panel.glb` measured on its own; `check_item.py`. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (7 parts, 1,000 triangles, 0.04 MB).

## Problems

- **MEDIUM: the top bar holds nothing and nothing holds it.**
  - Evidence: the bar is at z 1.8935 to 1.9125. The two clamps end at z 1.881, 12.5 mm lower, and the glass is 11 mm lower. At the wall end the bar stops 0.5 mm from the channel, which ends at z 1.900, half way up the bar.
  - Change: make the clamps reach the bar: height `.048`, centre `H - .027`. Make the wall channel `H + .014` high and start the bar 5 mm further left, so its end sits in the channel.
- **LOW: the panel stops 5.5 mm short of the shower screen.**
  - Evidence: the bathroom puts it from the wall to 0.750, and the post of the screen starts at 0.7555.
  - Change: set `W = .755`.
- **LOW: the glass does not sit in its channels.**
  - Evidence: 0.5 mm of air at the wall channel and at the bottom channel.
  - Change: make the glass 5 mm longer at the wall end and at the bottom.

## Checked and fine

- 0.75 x 1.91, glass 8 mm, fits the 0.80 side of the tray. Clear glass with a light tint.
- The wall end is flat, so it stands against the tiles.
- No close faces of two different colours (under 0.35 mm) that would flicker.

Verdict: FIX THEN PASS
