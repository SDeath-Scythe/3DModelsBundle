# White roof edge

Thick low white wall for the edge of the roof, 2.4 m long and 0.8 m high, with a flat cap. It repeats side by side.

- **Size:** 2.40 m wide, 0.44 m deep, 0.80 m high.
- **Origin:** on the roof, middle; the outer face is on y = 0 and the wall goes back from it.
- **Files:** `white-parapet.glb`, `white-parapet.html` (viewer), `white-parapet.blend`, `scripts/build.py`, `renders/`.

**Parts:** `cap`, `groove`, `skirting`, `wall`.

**To recolor:** plaster is `render_white`. All materials: `render_white`, `groove_shadow`, `skirting_grey`.

**Guessed:** the thickness.

**Checks:** `check_item.py` passes (4 parts, 128 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.
