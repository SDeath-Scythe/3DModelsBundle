# Headboard for the double bed: review round 1

Reviewed: pictures 00 to 07, `scripts/build.py`, `check_item.py`, and `headboard-double.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (38 parts, 4,920 triangles, 0.43 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. Small dark notches where the upright strips meet the long strip.**
- Evidence: 02, at the crossing. The upright strips start 1 mm short of the long strip and sit 2 mm further back (front at y = -0.029, long strip at -0.031), so a black gap shows on the upper side.
- Fix: make the uprights run 1 mm closer to the long strip (height `z1 - z0` instead of `z1 - z0 - .002`) and use the same depth, `T - .015`, for both.

**L2. The socket switches are hard to see.**
- Evidence: 02: the switches are white on white and stand out only 1 mm more than the socket faces.
- Fix: add a small red mark, or a thin grey gap around each rocker.

**L3. The dark pore marks in the walnut texture look like printed dashes.**
- Evidence: 02, all panels: short, hard-edged marks of similar length, close to a bamboo pattern. This comes from the shared `wood_walnut.jpg`, so it shows on every walnut item.
- Fix: in `make_textures.py` make the pores thinner (1 px), longer, and about half as strong. One change fixes all the walnut items.

## What is good

- Matches the description: walnut panels, slim 12 mm aluminium strips in real grooves, a double socket at each side.
- Size is believable: 3.00 x 1.17 m, 32 mm panels, 75 mm deep end frames. Sockets at z = 0.60 to 0.68 clear the 0.52 high bedside table.
- Back on y = 0, bottom on z = 0. Each board has its own cut of veneer, so no panel repeats next to itself. Nothing floats.

Verdict: PASS
