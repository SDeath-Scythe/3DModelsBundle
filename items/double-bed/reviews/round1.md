# Double bed: review round 1

Reviewed: pictures 01 to 07 at full size, `check_item.py`, and `double-bed.glb` measured on its own in Blender.
Checked against the written description of the reference, not against photos. Heights are Z above the floor, in metres.

`check_item.py`: PASS (24 parts, 107,592 triangles, 2.68 MB, 5 materials, 3 textures).

## Findings

### HIGH

**H1. The lower tips of both green cushions are cut off by the bed.**
- Evidence: 01, 03, 04 and 06. The bottom point of each diamond ends in a blunt, rounded cut about 8 to 10 cm wide, while the other three corners are sharp. In 04 it is a flat line on the sheet.
- Measured: the lowest point is z = 0.598. That is 44 mm (left) and 48 mm (right) below the top of `sheet_fold` at that spot. The tips go through `sheet_fold` and `sheet_top` and into `mattress`.
- Fix: raise both cushions by about 40 mm so the tip only presses in 5 to 8 mm. Bend or flatten the tip a little where it lands, or dent the bedding under it. Do it together with M1.

### MEDIUM

**M1. The pillows float, and the cushions lean on nothing.**
- Evidence: 03 and 05. There is a thin dark gap under the lower edge of the pillows, and open space between each cushion and its pillow.
- Measured: the closest point of each white pillow is 13 mm above `sheet_top`, so neither pillow touches the bed. The closest vertex of each cushion is 34 to 36 mm from its pillow.
- Fix: lower the pillows by about 18 mm so they sit in the bedding with a flattened lower edge. Move the cushions back towards the pillows until they touch, about 35 to 40 mm. Set these from measured contact, not fixed offsets.

**M2. The duvet is too short on the sides and foot.**
- Evidence: 04 and 05. Between the duvet edge and the green base there is a second pale strip, which is the bare mattress. The reference has the duvet hanging over the sides and foot.
- Measured: the straight hem is at z = 0.398 to 0.402 and the base top is at 0.370, so about 30 mm of mattress shows all the way round. `SHEET_DROP` is 0.20 but the mattress is 0.235 high.
- Fix: raise `SHEET_DROP` to about 0.28 to 0.30, so the hem covers the join and hangs 50 to 70 mm over the base. The collision box is already full height, so the cloth will fall in front of the base.

**M3. The duvet looks like a thin, tight sheet over a block.**
- Evidence: 01, 04 and 06. The top is a flat plane, and the long sides are straight with no folds.
- Measured: over the open part of the top (1.6 x 1.15 m) the height changes by only 4.4 mm in total, with a standard deviation of 0.5 mm. The cloth is 7 mm thick.
- Fix: give it some filling: a gentle crown of 15 to 25 mm, a softer and fatter edge, a thicker hem, and a few wide, shallow folds on the drops. A little extra cloth width or some pressure in the simulation should do it.

**M4. The folded-back band is a separate rectangle lying on the bed, not a fold.**
- Evidence: 01, 03, 05 and 06. In 06 all four edges can be seen, and it stops short of both sides like a place mat. In 03 there is a small dark notch at its rear left corner (about x 235, y 765).
- Measured: `sheet_fold` runs from x = -0.85 to 0.85, while the duvet reaches +/-0.925.
- Fix: either remove it, since the reference description has no such band, or make it a real turn-back: full width, going down both sides with the duvet, with its rear edge hidden under the pillows.

**M5. The duvet corners stick out stiffly.**
- Evidence: foot corners in 01, 04 and 05: the tips stand away from the bed and curl outwards, with a see-through gap to the base. Head corners in 07 (right), 05 (right) and 03 (far left): the cut end of the side drop stands out from the mattress like card, with a small ear on top.
- Measured: the foot corners reach x = -0.993 and 0.976, about 9 and 7 cm outside the base (0.898). The head corners reach 0.951 and 0.944, about 6 cm outside the mattress (0.890). A bedside table placed close to the bed could touch them.
- Fix: soften the cloth (lower `bending_stiffness`), let it settle for more frames, and round the two foot corners of the cloth so there is less spare material. At the head, pin or tuck the last few centimetres against the mattress.

**M6. The runner does not look gathered into the bow.**
- Evidence: 02 and 06. The band narrows in a smooth curve but stays flat, with no folds running to the knot, and then slides under the fan. The left end is a straight cut lying 5 cm inside the bed edge, so it reads as a flat cut-out.
- Measured: `runner` ends at x = -0.85; the duvet side is at -0.925.
- Fix: add 5 to 7 lengthwise folds that start near the middle and get deeper towards the knot. Let the left end go over the edge and hang down 10 to 15 cm, or give it a visible folded hem if it really stops on top.

### LOW

**L1. The pale piping of the two bases runs through itself at the middle join.**
- Evidence: 04, bottom centre, and 01 at the front join: a small lump where the two lines meet.
- Measured: `base_left_piping` reaches x = +0.006 and `base_right_piping` reaches -0.006, so they overlap by 12 mm and each enters the other base.
- Fix: make each base 6 to 7 mm narrower on the inner side, or keep the piping within its own half.

**L2. The head end is not exactly at y = 1.00.**
- Measured: the duvet and the pillows reach y = 1.018. The mattress and bases stop at 0.990. The origin is right for the nominal 1.80 x 2.00 bed, but a bed placed with y = 1.00 on the headboard face would go 18 mm into it.
- Fix: keep everything behind y = 1.00, or write "headboard face at y = 1.02" in `NOTES.md`.

**L3. The pillow and cushion corners are very thin and sharp.**
- Evidence: 05 and 07. From the side they are pointed like a lens, with no seam or edge.
- Fix: round the corners slightly and add a thin seam line.

**L4. The viewer file is older than the model.**
- Evidence: `double-bed.html` was written at 12:48, `double-bed.glb` at 12:53.
- Fix: make it again after the fix round, then test it.

## What is good

- Real scale: base 1.80 x 1.98 m, mattress top at 0.606, feet on z = 0, origin on the floor in the middle, foot end facing the front.
- Clear part names under one root. All meshes are closed with outward normals, and the cloth, runner and bow do not pass through themselves. No studio objects in the GLB.
- The olive colour is right, and the two-part base, low pale piping and small dark feet match the description.
- The pleated fan bow is the best part: crisp pleats, believable thickness, and it sits properly on the bed.
- Well under the size and triangle limits.

Verdict: FIX THEN PASS
