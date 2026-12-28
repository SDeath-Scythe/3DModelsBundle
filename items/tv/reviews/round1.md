# Wall TV: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `tv.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (9 parts, 2,316 triangles, 0.12 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The bracket cannot be told apart from the TV.**
- Evidence: 03: plate, arms and housing are all near black.
- Fix: make `metal_dark` lighter, about #6a6c6f. This shows only from behind.

## What is good

- Slim panel (12 mm at the edge) with thin bezels, small chin and standby light. Good as it is.
- 0.966 x 0.562 m is a true 43 inch size. The whole set stands 61 mm off the wall.
- Back of the bracket on y = 0, the TV extends to -Y, and the origin is at the bottom middle. All parts are connected.

Verdict: PASS
