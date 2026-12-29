# Office ceiling section with light panels

A 2.4 m square of office ceiling: 60 cm tiles in a white metal grid with two flat light panels. It repeats in both directions.

- **Size:** 2.40 m wide, 2.40 m deep, 0.03 m high.
- **Origin:** middle; the visible face is z = 0 and looks down, and it goes up from there.
- **Files:** `ceiling-grid-led.glb`, `ceiling-grid-led.html` (viewer), `ceiling-grid-led.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grid_cross_*_*` (20), `grid_long_*` (5), `panel_back_*` (2), `panel_frame_*` (2), `panel_light_*` (2), `tile_*_*` (14).

**To recolor:** All materials: `metal_white`, `light_panel`, `tile_mineral`.

**Guessed:** the parts above the tiles.

**Checks:** `check_item.py` passes (45 parts, 1,012 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.
