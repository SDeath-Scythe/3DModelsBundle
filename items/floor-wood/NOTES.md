# Wood plank floor

A square of floor, 2.4 x 2.4 m, in honey coloured wood planks. It repeats in both directions.

- **Size:** 2.40 m wide, 2.40 m deep, 0.01 m high.
- **Origin:** middle; the walking surface is z = 0 and it goes down from there.
- **Files:** `floor-wood.glb`, `floor-wood.html` (viewer), `floor-wood.blend`, `scripts/build.py`, `renders/`.

**Parts:** `plank_*_*` (32), `underlay`.

**To recolor:** All materials: `wood_honey_1`, `wood_honey_2`, `wood_honey_3`, `joint_brown`.

**Guessed:** plank length and joints.

**Checks:** `check_item.py` passes (33 parts, 396 triangles, 0.29 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The last plank of a row runs on into the first one of the next section, so the joint does not show.
