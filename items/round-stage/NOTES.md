# Curved stage

Low white stage with a curved front, a grey stone top, one curved step and a line of warm light under its edge.

- **Size:** 3.20 m wide, 2.23 m deep, 0.30 m high.
- **Origin:** floor at the wall, middle of the straight back edge; the stage comes 1.9 m forward from y = 0.
- **Files:** `round-stage.glb`, `round-stage.html` (viewer), `round-stage.blend`, `scripts/build.py`, `renders/`.

**Parts:** `body`, `light_line`, `plinth`, `step_side`, `step_top`, `stone_top`.

**To recolor:** sides is `plaster_white`, top is `stone_grey`. All materials: `plaster_white`, `light_warm`, `plinth_grey`, `stone_grey`.

**Guessed:** the line of light.

**Checks:** `check_item.py` passes (6 parts, 4,752 triangles, 0.19 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the light line runs to the back on both sides.
