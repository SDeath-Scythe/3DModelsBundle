# Outside wall section with two windows

An outside wall section, two floors high, with a grey panel that holds two small windows.

- **Size:** 4.00 m wide, 0.34 m deep, 6.40 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-two-windows.glb`, `facade-two-windows.html` (viewer), `facade-two-windows.blend`, `scripts/build.py`, `renders/`.

**Parts:** `panel`, `wall`, `window_*_frame` (2), `window_*_glass` (2).

**To recolor:** wall is `render_cream`. panel is `render_grey`. glass is `glass_blue`. All materials: `render_grey`, `render_cream`, `metal_dark`, `glass_blue`.

**Guessed:** window size.

**Checks:** `check_item.py` passes (6 parts, 828 triangles, 0.09 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The window frames now go 2 mm into the wall, so no line of light shows round them.
