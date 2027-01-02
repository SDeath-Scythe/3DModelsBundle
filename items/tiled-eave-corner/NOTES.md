# Green tiled eave, inside corner

The inside corner of the green tiled roof edge, where two `tiled-eave` runs meet along a tiled valley.

- **Size:** 1.30 m wide, 1.30 m deep, 0.73 m high.
- **Origin:** on the corner of the two wall faces, at the lowest edge.
- **Files:** `tiled-eave-corner.glb`, `tiled-eave-corner.html` (viewer), `tiled-eave-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back_boards`, `back_bracket_*`, `back_coping`, `back_edge_board`, `back_tiles`, `back_wall`, `back_wall_board`, `side_boards`, `side_bracket_*`, `side_coping`, `side_edge_board`, `side_tiles`, `side_wall`, `side_wall_board`, `valley`.

**To recolor:** tiles is `glaze_green`. All materials: `wood_cedar`, `glaze_green`, `glaze_green_dark`, `plaster_smooth`.

**Guessed:** the whole piece. No photo shows one.

**Checks:** `check_item.py` passes (15 parts, 5,528 triangles, 0.36 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The valley is now an open trough in place of a round pipe. The tiles, brackets and wall changed with `tiled-eave`.
