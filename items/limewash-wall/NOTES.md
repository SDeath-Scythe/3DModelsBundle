# Limewash wall

Inside wall section, 3.9 m high, painted with cloudy grey-green limewash.

- **Size:** 2.40 m wide, 0.12 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the room face is y = 0 and the wall goes back from it. Sections stand side by side every 2.40 m.
- **Files:** `limewash-wall.glb`, `limewash-wall.html` (viewer), `limewash-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `wall`.

**To recolor:** limewash is `limewash_grey`. All materials: `limewash_grey`.

**Guessed:** the strength of the clouds.

**Checks:** `check_item.py` passes (1 parts, 12 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the plaster is brushed and cloudy, where it looked like cloth before.
