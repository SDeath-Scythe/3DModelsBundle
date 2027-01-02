# Tiled wall with a wide door opening

A wall in white tiles with an opening 0.98 m wide and 2.09 m high, for `swing-door` and `fire-door`.

- **Size:** 1.20 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the tiled face is on y = 0.
- **Files:** `wall-tiled-door-wide.glb`, `wall-tiled-door-wide.html` (viewer), `wall-tiled-door-wide.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grout_bed`, `tile_left_*` (7), `tile_right_*` (7), `tile_top_*_*` (4), `wall`.

**To recolor:** tiles is `tile_wave`. All materials: `grout_white`, `tile_wave`, `paint_wall`.

**Guessed:** the width.

**Checks:** `check_item.py` passes (20 parts, 27,268 triangles, 0.35 MB) and the viewer test passes. Reviews are in `reviews/`.
