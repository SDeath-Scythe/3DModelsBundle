# Tiled bathroom wall

A bathroom wall, 1.2 m wide, covered in white tiles with a wave pattern. It repeats side by side.

- **Size:** 1.20 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the tile face is on y = 0.
- **Files:** `wall-tiled.glb`, `wall-tiled.html` (viewer), `wall-tiled.blend`, `scripts/build.py`, `renders/`.

**Parts:** `grout_bed`, `tile_*_*` (18), `wall`.

**To recolor:** All materials: `grout_white`, `tile_wave`, `paint_wall`.

**Guessed:** tile size and wave depth.

**Checks:** `check_item.py` passes (20 parts, 52,908 triangles, 0.27 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The waves are softer now. Tiles are linked copies, and all 18 are in the GLB.
