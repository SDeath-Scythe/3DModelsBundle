# Porthole wall

White partition section with five round openings of different sizes, each with a smooth rim.

- **Size:** 2.40 m wide, 0.18 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the room face is y = 0 and the wall goes back from it. Sections stand side by side every 2.40 m.
- **Files:** `porthole-wall.glb`, `porthole-wall.html` (viewer), `porthole-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `rim_*` (5), `wall`.

**To recolor:** plaster is `plaster_white`, rims is `wood_oak`. All materials: `wood_oak`, `plaster_white`.

**Guessed:** the number, the size and the place of the openings.

**Checks:** `check_item.py` passes (6 parts, 3,886 triangles, 0.32 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the wood runs round the rings.
