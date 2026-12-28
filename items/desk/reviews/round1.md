# Writing desk: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `desk.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (47 parts, 5,512 triangles, 0.46 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The text says the drawers slide open, but the viewer has no button for it.**
- Evidence: `item.json` has `"moves": []`.
- Fix: add a move for `drawer_1`, `drawer_2` and `drawer_3`, slide [0, 0, 0.30].

**L2. The dark pore marks in the walnut texture look like printed dashes.**
- Evidence: 02, drawer fronts: short, hard-edged marks of similar length, close to a bamboo pattern. This comes from the shared `wood_walnut.jpg`, so it shows on every walnut item.
- Fix: in `make_textures.py` make the pores thinner (1 px), longer, and about half as strong. One change fixes all the walnut items.

## What is good

- Three drawers with bar handles, panel leg, back panel and cable hole. All clean in the pictures.
- Size 1.20 x 0.50 x 0.75 with 0.775 clear knee width and 0.676 clear knee height, which suits a chair.
- All three drawers slide 0.36 out along -Y without touching anything, and each takes its 10 parts with it.
- Stands on z = 0, centred, nothing floating.

Verdict: PASS
