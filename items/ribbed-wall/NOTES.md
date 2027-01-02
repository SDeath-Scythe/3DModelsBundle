# Ribbed wall

Inside wall section with narrow upright cream boards up to 2.7 m and plain limewash above.

- **Size:** 2.40 m wide, 0.15 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the plain wall above is y = 0 and the boards stand 2.2 cm out from it. Sections stand side by side every 2.40 m.
- **Files:** `ribbed-wall.glb`, `ribbed-wall.html` (viewer), `ribbed-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `boards`, `skirting`, `top_strip`, `wall`.

**To recolor:** boards is `panel_cream`, limewash is `limewash_grey`. All materials: `panel_cream`, `limewash_grey`.

**Guessed:** the width of a board and the height where the boards stop.

**Checks:** `check_item.py` passes (4 parts, 524 triangles, 0.09 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the boards stand proud of the wall, and two sections side by side meet in a groove.
