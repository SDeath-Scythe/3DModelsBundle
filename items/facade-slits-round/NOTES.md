# Outside wall block with round top slits

The same grey block with round tops on the slits, for the top of a building. It rises above the roof.

- **Size:** 4.80 m wide, 0.52 m deep, 8.10 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-slits-round.glb`, `facade-slits-round.html` (viewer), `facade-slits-round.blend`, `scripts/build.py`, `renders/`.

**Parts:** `block`, `cap`, `foot_band`, `slit_*_bar_*` (9), `slit_*_frame` (3), `slit_*_glass` (3).

**To recolor:** panel is `render_grey`. glass is `glass_blue`. All materials: `render_grey`, `render_white`, `metal_dark`, `glass_blue`.

**Guessed:** the back of the part above the roof.

**Checks:** `check_item.py` passes (18 parts, 1,824 triangles, 0.13 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The frames go into the wall, and the foot band ends flush.
