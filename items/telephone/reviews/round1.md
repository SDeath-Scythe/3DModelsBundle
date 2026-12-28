# Telephone: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `telephone.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (28 parts, 15,416 triangles, 0.54 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The digits look like a calculator display.**
- Evidence: 02: numbers made of separate bars, with gaps at the corners.
- Fix: make the bars overlap at the corners (length `w + s` instead of `w - s * 1.1`), so that they read as printed numbers.

**L2. The handset does not quite rest on its cradles.**
- Evidence: measured: 1.1 mm above both `cradle_ear` and `cradle_mouth`.
- Fix: lower the `handset` pivot by 1.3 mm.

**L3. The cord just stops at both ends.**
- Evidence: 03: no plug. Measured: 2.3 mm between the cord and the handset.
- Fix: add a 6 x 6 x 8 mm plug at each end, set into the handset and into the side of the body.

## What is good

- Reads at once as a white hotel desk phone, with a good handset shape and a believable coiled cord.
- Real size: body 165 x 215 mm, handset 210 mm long.
- Stands on z = 0. Keys are all the right way round, and nothing pokes through the body.

Verdict: PASS
