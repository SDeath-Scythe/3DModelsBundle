# Review round 1: pool table

Looked at: all 7 draft pictures; `scripts/build.py`; `item.json`; the GLB measured on its own (parts that touch, faces closer than 0.7 mm, sizes); the reference photos. The changes below were built on a copy outside the repo and measured again. Heights are z above the floor and front is -y, in metres.

Measured: 69 parts, 32,524 triangles, 1.15 MB, lowest point z 0.0003.

## Problems

- **MED: the "Break" move rolls the cue ball straight through a cue.**
  - Evidence: `ball_cue` goes from (-.18, .05) to (.37, .01). The tip of `cue_back` lies at (.12, .03), right on that line, and the ball cuts 13.6 mm into it. The two tips are 6 cm apart and the ball is 5.7 cm wide, so it cannot get out between them.
  - Change: in the cue line, `(.12, sy * .03, .7725)` to `(.12, sy * .07, .7713)`. The ball then clears the back cue by 12 mm and the front one by 64 mm.
- **MED: the two middle pockets stick out through the side of the table.**
  - Evidence: the cup is widest (y 0.631) at z 0.680, but the sloping board is at y 0.6275 there. It shows 3.5 mm outside the wood, front and back: the small dark mark in the middle of picture 04.
  - Change: raise the lower part of `cup` by 20 mm: `.667` to `.687` (twice), `.680` to `.700`, `.684` to `.704`, `.673` to `.693` (twice). Nothing sticks out after that.
- **LOW: the cues sink into the rail.**
  - Evidence: both cues cut the inner edge of `rail_left` and the cushion behind it (about 1 mm), and the tips hang 1.6 mm above the cloth.
  - Change: butt height `.8222` to `.8243` (with the tip height .7713 above). The cues then clear the rail by 1.5 mm and the tips rest on the cloth.
- **LOW: the white sights can flicker.**
  - Evidence: all 18 stand only 0.6 mm above the rail.
  - Change: `TOP - .0006` to `TOP - .0002` in both sight lines, which gives 1.0 mm.
- **LOW: the button says "Break" but no ball is hit and the triangle stays on.**
  - Evidence: the cue ball stops 6 cm short of the triangle.
  - Change in `item.json`: label `Break` to `Roll the cue ball`.

## Checked and fine

- 2.33 x 1.33 outside, 2.00 x 1.00 between the cushion noses (2 to 1), rail top at 0.802. Right for an 8 foot table.
- Balls 57.2 mm across, 15 in the triangle, none cut each other. Cues 1.45 m long.
- Black rails, silver corners, flared legs with a board between them and round feet: as in the photos.
- The cloth, the cushion ends and the corner pockets look right from above.
- No loose parts. `cloth_green` and `ball_cue` exist, and the move goes along the table.

Verdict: FIX THEN PASS
