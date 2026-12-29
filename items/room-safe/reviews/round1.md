# Review round 1: room-safe

Looked at: all 7 pictures of the fast draft; `scripts/build.py`; `item.json`; `room-safe.glb` measured on its own (parts that touch nothing, faces closer than 0.7 mm, sizes); the door turned in 12 steps and tested against the fixed parts. No photo of this one was available, so it is judged against ordinary real ones. The changes below were tried on a copy outside the repo. Heights are z above the floor and front is -y, in metres.

## Problems

- **LOW: the green OPEN on the display can flicker.**
  - Evidence: all 15 bars are 0.4 mm in front of the display.
  - Change: bar centre y `-.0112` to `-.0116` in the `text_bar_*` line (gap 0.8 mm). Leave the `-.0112` of the keys.

## Checked and fine

- 0.40 x 0.35 x 0.24: right for a room safe that takes a small laptop.
- The `door` node is on the left hinge line and turns out to the front. It cuts through nothing on the way; only the hinge pins sit in the side wall.
- The bolts are drawn back (they end 7 mm short of the inner frame), which goes with OPEN on the display.
- All 52 parts are joined. Swatch material `paint_safe` exists. 0.25 MB.

Verdict: FIX THEN PASS
