# Outside wall block with tall slits

An outside wall section, two floors high: a grey block with three tall window slits.

- **Size:** 4.80 m wide, 0.49 m deep, 6.40 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-slits.glb`, `facade-slits.html` (viewer), `facade-slits.blend`, `scripts/build.py`, `renders/`.

**Parts:** `block`, `sill_*` (3), `slit_*_bar_h*` (9), `slit_*_frame` (3), `slit_*_glass` (3).

**To recolor:** panel is `render_grey`. glass is `glass_blue`. All materials: `render_grey`, `render_white`, `metal_dark`, `glass_blue`.

**Guessed:** slit depth and what is behind the glass.

**Checks:** `check_item.py` passes (19 parts, 2,428 triangles, 0.15 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The window frames now go 2 mm into the wall, so no line of light shows round them. The sill also reaches the foot of each slit.
