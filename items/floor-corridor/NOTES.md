# Corridor floor with a border

A corridor floor, 1.80 m wide and 2.4 m long, in speckled tiles between two dark red marble borders. It repeats end to end.

- **Size:** 1.80 m wide, 2.40 m deep, 0.01 m high.
- **Origin:** middle; the walking surface is z = 0. It repeats along the corridor.
- **Files:** `floor-corridor.glb`, `floor-corridor.html` (viewer), `floor-corridor.blend`, `scripts/build.py`, `renders/`.

**Parts:** `border_left_*` (4), `border_right_*` (4), `grout_bed`, `tile_*_*` (40).

**To recolor:** All materials: `marble_red`, `grout_grey`, `tile_speckled`.

**Guessed:** corridor width and tile size.

**Checks:** `check_item.py` passes (49 parts, 5,196 triangles, 0.58 MB) and the viewer test passes. Reviews are in `reviews/`.
