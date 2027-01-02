# Office ceiling with round lights

A 2.4 m square of office ceiling: 60 cm tiles in a white metal grid with two round lights. It repeats in both directions.

- **Size:** 2.40 m wide, 2.40 m deep, 0.09 m high.
- **Origin:** middle; the visible face is z = 0 and looks down, and it goes up from there.
- **Files:** `ceiling-grid.glb`, `ceiling-grid.html` (viewer), `ceiling-grid.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grid_cross_*_*` (20), `grid_long_*` (5), `light_bulb_*` (2), `light_can_*` (2), `light_reflector_*` (2), `light_trim_*` (2), `tile_*_*` (14), `tile_light_*` (2).

**To recolor:** All materials: `metal_white`, `light_warm`, `metal_silver`, `tile_mineral`.

**Guessed:** the parts above the tiles.

**Checks:** `check_item.py` passes (49 parts, 4,436 triangles, 0.27 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The lights now touch their rings and the tiles.
