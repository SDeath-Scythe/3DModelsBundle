# Review round 1: room-number-plate

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `room-number-plate.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. Metres, front is -y.

## Problems

None.

## Checked and fine

- 0.170 x 0.120 x 0.013: right for beside a door. Three of the 5 cm digits fit inside the brass frame.
- The back is on y = 0. All three parts are joined and no faces are close enough to flicker. Swatch material `plate_dark` exists. The text matches.
- The material `cream` in the script is not used; it does no harm.

Verdict: PASS
