# Open doorway wall

Inside wall section with a plain opening 1.2 m wide, lined in pale plaster.

- **Size:** 2.40 m wide, 0.14 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the room face is y = 0 and the wall goes back from it. Sections stand side by side every 2.40 m.
- **Files:** `open-doorway-wall.glb`, `open-doorway-wall.html` (viewer), `open-doorway-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `lining_left`, `lining_right`, `lining_top`, `wall`.

**To recolor:** limewash is `limewash_grey`, lining is `plaster_white`. All materials: `plaster_white`, `limewash_grey`.

**Guessed:** the lining of the opening.

**Checks:** `check_item.py` passes (4 parts, 80 triangles, 0.12 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** calmer lime plaster.
