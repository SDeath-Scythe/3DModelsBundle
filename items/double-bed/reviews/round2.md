# Double bed: review round 2

Reviewed: pictures 00 to 07 at full size (and enlarged crops), `check_item.py`, and `double-bed.glb` measured on its own in Blender.
Heights are Z above the floor, in metres. The foot end is at -Y.

`check_item.py`: PASS (23 parts, 116,928 triangles, 2.80 MB, 5 materials, 3 textures).

## Round 1 points

| Point | Fixed? | Evidence |
|---|---|---|
| H1 cushion tips cut off by the bed | Yes | 03, 04: all four corners of both diamonds are whole. The lowest cushion points are z = 0.653 and 0.654, 2 mm above the duvet. No crossing with the duvet or mattress. |
| M1 pillows float, cushions lean on nothing | Yes, small leftover | Both pillows come within 1 mm of the duvet and each cushion within 1 mm of its pillow, with no crossing. The left pillow rests only on its outer end, see N1. |
| M2 duvet too short | Yes | 04, 05: no bare mattress on the sides or foot. The straight hem is at z = 0.302 to 0.310 and the base top is at 0.370, so it covers the join by 60 to 68 mm. |
| M3 duvet looks like a thin, tight sheet | Yes | 01, 04: rounded edges and soft waves on the drops. The open top now varies by 20 mm (was 4.4) and the cloth is 16 mm thick (was 7). |
| M4 folded band looks like a place mat | Yes | 01, 03, 06: the band is gone, and there is no `sheet_fold` part in the GLB. |
| M5 duvet corners stick out | **Head yes, foot no** | Head: the side drops hang straight, at most 0.928, about 3.5 cm outside the base. Foot: still open, see below. |
| M6 runner not gathered into the bow | Yes | 02, 06: folds run into the knot (6 ridges measured from x = -0.1 to 0.25). The left end hangs over the side to z = 0.395. |
| L1 piping runs through itself at the join | Yes | 04: two separate lines. They stop at x = -0.0005 and +0.0005, with no crossing. |
| L2 head end past y = 1.00 | Yes | Furthest point is y = 0.9996 (right pillow). `NOTES.md` gives the headboard face at 1.00 m. |
| L3 thin, sharp pillow corners | Yes | 03, 04: the corners are rounded. The edge line is faint, which is fine at this scale. |
| L4 viewer older than the model | Yes | `double-bed.html` contains exactly the current GLB. |

## Still open

### MEDIUM

**M5. The two foot corners of the duvet still stick out, and further than before.**
- Evidence, left corner: in 01 (the main picture) the hem breaks into a short crumpled flap with a notch beside it. In 04 it stands off the bed as a curled tab.
- Evidence, right corner: in 04 the hem jumps up in a step, with a ragged edge and a pointed flap behind it. In 05 it is a crumpled end hanging in the air, and in 06 a tab sticks out past the foot.
- Measured: the left corner reaches x = -1.021, about 13 cm outside the base (round 1 noted 9). The right corner reaches y = -1.162, 17 cm past the foot of the base, while the rest of the foot hem is at about -1.04 to -1.06. At the right corner the hem rises from 0.302 to about 0.38.
- Measured: the cloth passes through itself at both corners (229 crossing triangle pairs: 86 at the left, 135 at the right, 8 just outside those areas). Round 1 found none.
- Judgement on the stated leftovers: writing the reach in `NOTES.md` helps with placing the bed, but not with the look. The flap is not limited to 04 and 06, and the left corner shows in the main picture.
- Fix: do not depend on the simulation here. Shape each foot corner as one or two soft vertical folds close to the bed, with the hem level at about z = 0.30 and nothing more than about 7 cm outside the base. Or tuck the corners flat, as hotel beds often have. Then check that the cloth does not cross itself.

## New problems

### LOW

**N1. The left pillow is slightly tilted off the bed.**
- Evidence: 03, a thin dark line under its lower edge.
- Measured: the gap is 1 mm at the outer end and grows to 8 to 10 mm over the inner half. The right pillow stays within 5 mm.
- Fix: turn it by about 1 degree so the whole lower edge lands, or let the edge press in a little.

**N2. `NOTES.md` does not match the model.**
- It says the duvet hangs up to 0.12 m outside the base. That is about right for the side (0.13), but it is 0.17 m past the foot. It also says all round 1 points are fixed, and M5 is not.
- Fix: correct both lines after the corners are done.

**N3. The backs of the white pillows are lumpy.**
- Evidence: 07, many small dents that look more like crumpled paper than a filled pillow. The fronts are fine, and a headboard would hide the backs.
- Fix: optional. Smooth the back or use fewer, wider dents.

## What is good

- The bedding now has real volume and covers the mattress as it should.
- Pillows and cushions rest on each other believably, with whole corners.
- The runner and bow now read as one gathered piece of cloth, and are the best part of the model.

Verdict: FIX THEN PASS
