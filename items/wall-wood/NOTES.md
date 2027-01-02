# Wood panel wall

A wall for inside, 1.2 m wide, in wood panels with thin black lines between them. It repeats side by side.

- **Size:** 1.20 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor, middle; the wood face is on y = 0.
- **Files:** `wall-wood.glb`, `wall-wood.html` (viewer), `wall-wood.blend`, `scripts/build.py`, `renders/`.

**Parts:** `inlay_*` (6), `panel_*` (7), `wall`.

**To recolor:** wood is `wood_orange`. All materials: `inlay_black`, `wood_orange`, `paint_wall`.

**Guessed:** heights of the lines.

**Checks:** `check_item.py` passes (14 parts, 168 triangles, 0.31 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The boards end exactly at the edge of the section with no rounding, so a row of sections shows no joints.
