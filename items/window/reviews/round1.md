# Window: review round 1

Reviewed: no pictures yet, so only the geometry was judged, `scripts/build.py`, `check_item.py`, and `window.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (28 parts, 3,248 triangles, 0.12 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The text says the sash slides open, but the viewer has no button for it.**
- Evidence: `item.json` has `"moves": []`.
- Fix: add a move for `sash_sliding`, slide [0.80, 0, 0].

**L2. Nothing closes the gap where the two sashes meet.**
- Evidence: measured: they overlap by 48 mm in width, with 8 mm of open air between them (y = -0.004 to 0.004).
- Fix: add a slim dark brush seal, about 6 mm deep, on the meeting bar of the fixed sash.

## What is good

- Size 1.796 x 1.676 x 0.086 m fits the 1.80 x 1.70 opening above the 20 mm sill of `wall-window`.
- The sash slides 0.825 along +X without touching anything, and takes its handle, lock and seals with it.
- No two parts overlap. Grey aluminium frame, clear glass, dark seals. The origin is at the bottom middle, and the frame is centred on y = 0, which is right for a part that sits inside a wall.

Verdict: PASS for the geometry. Look at the 7 pictures once they are made
