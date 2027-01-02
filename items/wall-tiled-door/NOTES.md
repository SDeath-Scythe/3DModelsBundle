# Tiled wall with a bathroom door opening

A bathroom wall, 1.2 m wide, in the same white wave tiles as `wall-tiled`, with an opening for `bathroom-door`.

- **Size:** 1.20 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor in the middle of the opening; the tile face is on y = 0.
- **Files:** `wall-tiled-door.glb`, `wall-tiled-door.html` (viewer), `wall-tiled-door.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grout_bed`, `tile_left_*` (7), `tile_right_*` (7), `tile_top_*_*` (4), `wall`.

**To recolor:** tiles is `tile_wave`. All materials: `grout_white`, `tile_wave`, `paint_wall`.

**Guessed:** tile size and wave depth.

**Checks:** `check_item.py` passes (20 parts, 27,268 triangles, 0.36 MB) and the viewer test passes. Reviews are in `reviews/`.
