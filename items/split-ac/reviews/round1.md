# Split air conditioner: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `split-ac.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (10 parts, 2,184 triangles, 0.10 MB).

## Findings

### HIGH

**H1. The louvres are buried inside the body.**
- Evidence: 01 and 02: the outlet is a flat black slope with one thin white line and small ticks across it. Measured on the GLB: every point of `flap_1_blade` is inside `shell_back`, so it is never seen, and `flap_2_blade` comes out by only 3.9 mm.
- Fix: `build.py` was changed after this GLB was made (12:57:37 against 12:56:44). By its numbers both blades now lie along the slope, about 8 mm in front of it, and inside the end caps. Build again, and check in picture 02 that two full blades can be seen.

### MEDIUM

**M1. The louvre should be dark, but the blades are white.**
- Evidence: the reference has a dark louvre. `flap_1_blade` and `flap_2_blade` use `plastic_white`. It does not show yet because of H1, but after a new build they will cover most of the dark outlet.
- Fix: give both blades a dark grey, for example `mat("plastic_louvre", "#3a3c3f", .4)`, a little lighter than the outlet so that they can be told apart.

### LOW

None.

## What is good

- The white casing is good: rounded top, end caps, seam, top grille and a readable display.
- Real size: 0.90 x 0.216 x 0.297 m.
- Back on y = 0, extends to -Y, origin at the bottom middle.

Verdict: FIX THEN PASS
