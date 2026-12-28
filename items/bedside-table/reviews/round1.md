# Bedside table: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `bedside-table.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (20 parts, 2,108 triangles, 0.34 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The table is a very tight fit between the bed and the headboard's end frame.**
- Evidence: measured on the GLBs: the duvet reaches x = 0.951 at the head end, and the end frame starts at x = 1.445. That leaves 0.494 for a 0.50 wide table.
- Fix: make `W` 0.46, or set the table 45 mm forward of the headboard panel when the room is put together, so it stands in front of the end frame.

**L2. The dark pore marks in the walnut texture look like printed dashes.**
- Evidence: 02, drawer front: short, hard-edged marks of similar length, close to a bamboo pattern. This comes from the shared `wood_walnut.jpg`, so it shows on every walnut item.
- Fix: in `make_textures.py` make the pores thinner (1 px), longer, and about half as strong. One change fixes all the walnut items.

## What is good

- Right shape: one drawer, an open shelf, panel sides, bar handle. Size 0.50 x 0.42 x 0.52 (0.452 deep with the handle) is normal for a small bedside table.
- The drawer slides 0.30 out along -Y without touching anything (tested in 25 steps), and all 10 drawer parts move with the `drawer` pivot.
- Stands on z = 0, centred, nothing floating. The largest overlap between parts is 1.8 mm, where the handle posts enter the bar.

Verdict: PASS
