# Outside wall section with one window

An outside wall section, one floor high, with one sliding window. It repeats side by side.

- **Size:** 2.40 m wide, 0.33 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-one-window.glb`, `facade-one-window.html` (viewer), `facade-one-window.blend`, `scripts/build.py`, `renders/`.

**Parts:** `sill`, `wall`, `window_bar_v*`, `window_frame`, `window_glass`.

**To recolor:** wall is `render_cream`. glass is `glass_blue`. All materials: `render_white`, `render_cream`, `metal_dark`, `glass_blue`.

**Guessed:** window layout behind the glass.

**Checks:** `check_item.py` passes (5 parts, 612 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The window frames now go 2 mm into the wall, so no line of light shows round them. The sill is deeper, so nothing is hollow under the frame.
