# Coat stand: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `coat-stand.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (16 parts, 19,876 triangles, 0.72 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The knob on top has a flat top and straight facets.**
- Evidence: 02: the top ends in a small flat disc, and the outline of the knob is made of short straight lines.
- Fix: add about 6 points to the profile between z = 1.70 and 1.78, for example with `smooth_path`, so that it closes in a round dome.

**L2. The legs run straight into the post.**
- Evidence: 03: four humps meet the post at z = 0.44 with no joint.
- Fix: add a turned ring, about 30 mm radius and 15 mm high, just above the legs.

## What is good

- Clearly a turned wood coat stand: beads on the post, seven curved hooks in two rows, four bent legs on small glides.
- Real size: 1.78 m high, 41 mm post, feet on a 0.45 m circle.
- Stands on z = 0, centred. Hooks and legs are properly set into the post, nothing floats.

Verdict: PASS
