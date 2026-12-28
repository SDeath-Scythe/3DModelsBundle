# Wardrobe: review round 1

Reviewed: pictures 01 to 03, `scripts/build.py`, `check_item.py`, and `wardrobe.glb` measured on its own in Blender.
Checked against a written description of the reference, not against photos. Heights are Z above the floor (or above the item's origin for wall items), in metres.

`check_item.py`: PASS (52 parts, 7,068 triangles, 0.50 MB).

## Findings

### HIGH

None.

### MEDIUM

None.

### LOW

**L1. The doors have nothing to pull.**
- Evidence: 01 and 02: plain frames on both doors.
- Fix: add a slim recessed or raised pull strip on the outer stile of each door, no more than 3 mm proud. The gap between the doors is only 4 mm, so a pull on the rear door must be recessed.

**L2. The viewer has no button for the sliding door.**
- Evidence: `item.json` has `"moves": []`, although the title says "with a sliding mirror door".
- Fix: add a move for `door_mirror`, slide [0.60, 0, 0].

**L3. The bottom track hangs over the edge of the closet floor.**
- Evidence: measured: track front at y = -0.278, floor front at y = -0.270, so 8 mm has nothing under it.
- Fix: make `floor_closet` 10 mm deeper at the front, or the track 46 mm deep.

## What is good

- Matches the description: walnut, a full-height mirror door, a second sliding door, and an open column with five shelves.
- Size 1.80 x 0.60 x 2.25 is right for a wardrobe with hangers, and the hangers clear the doors by 67 mm.
- Both doors slide 0.629, the full width of a door, without touching each other, the frame, the shelf or the hangers.
- Stands on z = 0, centred, nothing floating.

Verdict: PASS
