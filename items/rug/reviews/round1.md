# Zigzag rug: review round 1

Reviewed: pictures 01 and 02 (03 not made yet), `scripts/build.py`, `check_item.py`, and `rug.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (2 parts, 20,400 triangles, 1.16 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. A thin dark line and a few light specks where the weave meets the edge band.**
- Evidence: 02, along the front edge. The two parts overlap by only 2.7 mm.
- Fix: let the weave run 3 mm further under the band (`IW, ID = W - 2 * BIND + .006, D - 2 * BIND + .006`).

**L2. The edge band is very smooth.**
- Evidence: 02: it looks like a plastic tube next to the woven field.
- Fix: raise the normal strength from 0.5 to about 1.0, and flatten the band a little.

## What is good

- The beige zigzag is clear, even and at a believable scale.
- 2.40 x 1.70 m and 11 to 14 mm thick, right for a bedroom rug.
- Lies on z = 0, centred. The binding follows the slightly uneven surface.

Verdict: PASS
