# Arched window wall

Inside wall section with a large arched window, white bars and a deep white surround.

- **Size:** 2.40 m wide, 0.17 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the room face is y = 0 and the wall goes back from it. Sections stand side by side every 2.40 m.
- **Files:** `arched-window-wall.glb`, `arched-window-wall.html` (viewer), `arched-window-wall.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bar_*` (2), `bar_cross`, `frame`, `frame_foot`, `glass`, `sill`, `surround`, `surround_foot`, `wall`.

**To recolor:** frame is `frame_white`, surround is `plaster_white`, limewash is `limewash_grey`. All materials: `frame_white`, `glass_clear`, `stone_grey`, `plaster_white`, `limewash_grey`.

**Guessed:** the width of the bars.

**Checks:** `check_item.py` passes (10 parts, 1,204 triangles, 0.17 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** a higher cross bar and a colour button for the surround.
