# Review round 1: floor-number-plate

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `floor-number-plate.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes). No photo was available, so it is judged against ordinary real ones. The changes below were built and measured on a copy outside the repo. Metres, front is -y.

## Problems

- **LOW: the word FLOOR can flicker.**
  - Evidence: it is 0.4 mm in front of the plate.
  - Change: `(0, -.0184, -.136)` to `(0, -.0190, -.136)` (gap 1.0 mm, the same plane as the middle of the line above it).

## Checked and fine

- 0.300 x 0.380 is right between lifts. The empty field is 0.29 high, so the digits at three times their size (0.15 high, G 0.134 wide) fit.
- The back is on y = 0. Plate, line and four pins are joined. Swatch material `plate_dark` exists. The text matches.

Verdict: FIX THEN PASS
