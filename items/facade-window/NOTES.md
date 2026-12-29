# Outside wall section with a framed window

An outside side wall section, one floor high, with one square window in a grey frame. It repeats side by side.

- **Size:** 4.00 m wide, 0.34 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-window.glb`, `facade-window.html` (viewer), `facade-window.blend`, `scripts/build.py`, `renders/`.

**Parts:** `surround`, `wall`, `window_frame`, `window_glass`.

**To recolor:** wall is `render_cream`. panel is `render_grey`. glass is `glass_blue`. All materials: `render_grey`, `render_cream`, `metal_dark`, `glass_blue`.

**Guessed:** window size.

**Checks:** `check_item.py` passes (4 parts, 716 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The window frames now go 2 mm into the wall, so no line of light shows round them. The grey frame reaches back to the window, so no line of the wall color shows.
