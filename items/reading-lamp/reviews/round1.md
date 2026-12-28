# Reading lamp: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `reading-lamp.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (10 parts, 4,076 triangles, 0.15 MB).

## Findings

### HIGH

**H1. This is a different kind of lamp from the one described.**
- Evidence: the reference is a chrome wall lamp with a fabric shade. 01 shows a white metal spotlight with cooling slots. The GLB has no fabric material, and only the arm, ball and collar are chrome-like (`metal_silver`).
- Fix: make the wall plate polished chrome (`metal_silver`), and replace the `head_tube` spot with a small fabric shade: a slightly tapered drum about 0.13 wide at the bottom, 0.10 at the top and 0.12 high, open at both ends, off-white linen (`linen_n.jpg`), with a chrome ring and a warm bulb inside. Keep the arm and pivots. If the photos do show a white spotlight, this point falls away: write that in `reviews/round2.md`.

### MEDIUM

None.

### LOW

**L1. The flat wall plate is shaded as if it were a lens.**
- Evidence: 03: a curved light and dark sweep across the flat front. The front is one large fan of triangles that shares its smooth normals with the rounded rim.
- Fix: add a ring at `R_PLATE - .006` on the front face, or a lower smoothing angle for the plate.

**L2. The collar on the plate looks many-sided.**
- Evidence: 03: straight facets round the collar.
- Fix: use 48 segments, and check the smoothing across its 2 mm chamfer.

## What is good

- As a wall spotlight it is well made: real wall thickness, reflector, warm light, switch.
- Believable size: 90 mm plate, 153 mm reach. The back is on y = 0 and the lamp extends to -Y.
- The parts are connected, and the head turns on the ball with `lamp_head`.

Verdict: FIX THEN PASS
