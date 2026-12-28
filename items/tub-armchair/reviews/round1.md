# Tub armchair: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `tub-armchair.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (10 parts, 8,772 triangles, 0.34 MB).

## Findings

### HIGH

None.

### MEDIUM

**M1. The piping on the arms stops as a cut stub.**
- Evidence: 02, on the near arm: the dark cord ends in the open, well before the front of the arm. Measured: `shell_piping` ends at y = -0.295 and the arm front is at y = -0.358, so it is 63 mm short.
- Fix: `build.py` was changed after this GLB was made (13:12:48 against 13:12:16) and now dips both ends into the arm. Build again and check picture 02. Better still, carry the cord on round the top edge of the arm front, so that it does not end in view.

### LOW

**L1. The seat cushion hangs 3 mm above the seat base.**
- Evidence: 02 and 03 show a black line all round. Measured: base top at 0.292, cushion underside at 0.295, and 7.5 mm to the shell at the sides.
- Fix: start the cushion at z = 0.290 so that it rests on the base, and use `ri = r - T / 2 - .002`.

**L2. The first colour swatch is not the chair's own colour.**
- Evidence: `item.json` starts with #465e27, but the GLB velvet is #4d5a2c (the same as the double bed). Pressing the first swatch changes the green.
- Fix: use #4d5a2c as the first swatch.

## What is good

- Good rounded tub shape with soft arm fronts, a separate loose cushion and four small brown feet. The olive velvet matches the bed.
- Believable size: 0.74 wide, 0.76 deep, 0.78 high, seat at 0.46, arms at 0.62.
- Stands on z = 0. No part pokes through another one where it can be seen.

Verdict: FIX THEN PASS
