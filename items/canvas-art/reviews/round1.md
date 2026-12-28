# Agate canvas: review round 1

Reviewed: pictures 01 and 02 (03 not made yet), `scripts/build.py`, `check_item.py`, and `canvas-art.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (8 parts, 1,368 triangles, 0.42 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The gold is faint.**
- Evidence: 01: from a normal distance the picture reads as blue and white, with gold only in hairlines.
- Fix: make the gold bands about twice as wide in `art_agate_blue.jpg`, and add one or two wider gold veins.

## What is good

- A convincing agate picture, sharp enough close up, which runs round the edges without a visible seam (02).
- 1.20 x 0.80 x 0.035 m, a normal gallery canvas, with a stretcher frame and hangers behind.
- Back on y = 0, origin at the bottom middle, all parts connected.

Verdict: PASS
