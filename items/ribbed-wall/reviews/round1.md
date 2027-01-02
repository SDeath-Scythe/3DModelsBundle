# Review round 1: ribbed-wall

Looked at: 00_all_views, 01, 02 and 03 at full size, scripts/build.py, item.json, and the sizes of every part in the finished file; plus one extra test picture of two sections side by side

## Problems
1. (medium) Where two sections meet, one groove is missing, so there is a board of double width every 2.4 m. Evidence: the test picture of two sections; in build.py the groove is d = 7 mm deep, but the left and right edge points are only .0015 deep (lines `[(x + p, d * 0 + .0015)]` and `P = [(-W / 2, .0015)] ...`). Change: use d for both edge points, so the two halves make one full groove at the joint.
2. (low) The plain wall above the boards lies 22 mm behind y=0, so next to a limewash section there is a step above 2.7 m, while the boards themselves end level with that wall. Evidence: 05_side in 00_all_views; build.py `wall(... y0=.022, y1=.12)`. Change: put the plain wall on y=0 to .12 and move the boards, skirting and top strip 22 mm forward, so the boards stand in front of the wall. If the boards must stay on y=0, say in meta.tmp that this wall should meet other walls at a corner only.

## Checked and fine
- 40 boards of 6 cm, a good size
- Boards, skirting, top strip and wall touch; no gap to see
- 2.7 m is above the 2.5 m doorway, as the text says
- Grooves run upright and read well close up (02)
- Name, text and both swatches are right

Verdict: FIX THEN PASS
