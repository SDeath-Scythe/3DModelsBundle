# Review round 1: floor-wood

Looked at: all 7 pictures at full size; `scripts/build.py`; `item.json`; `floor-wood.glb` measured on its own (which parts touch, faces closer than 0.7 mm, sizes); the reference photos; `check_item.py`. The changes below were tried on a copy outside the repo: the end faces no longer lie in one plane, and all 24 plank corners then match across the section edge. Heights are z above the floor and front is -y, in metres.

`check_item.py`: PASS (33 parts, 396 triangles, 0.29 MB), with the usual note that the floor goes below z 0 (-0.0134). It does not see the first point.

## Problems

- **HIGH: the underlay lies in the same plane as the plank ends, on the left and right edges.**
  - Evidence: the underlay (up to z -0.0014) and all 24 end planks (down to z -0.009) both end at x +-1.2. The overlap is 7.6 mm high over the whole 2.4 m. Picture 03 shows it as a black band on the left edge, and picture 05 as black and orange pieces. It flickers in the viewer.
  - Change: make the underlay 2 mm shorter in x: `box("underlay", (S - .002, S, .012), ...)`. Keep it full size in y, because it closes the joint between two sections there.
- **LOW: a straight line shows every 2.4 m when the sections repeat.**
  - Evidence: in all 12 rows the grain jumps at the section edge, and in 5 rows the tone changes too. All these joints are at the same x, so a big floor gets a line right across. No real plank floor has that.
  - Change: let the first and the last plank of a row be one plank. Give both the same tone and the same `du`, and for the last one use `dv = dv_first - (length_first + length_last) / 2`.

## Checked and fine

- 2.40 x 2.40, walking surface on z = 0, planks 0.20 wide with 1.2 mm joints. The joints are spread well over the rows.
- The light honey colour is close to the floor in the photos.
- The text matches. No swatches and no `moves`.

Verdict: FIX THEN PASS
