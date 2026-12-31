# Outside wall section with a framed window

An outside wall section, one floor high, with one square window in a deep stepped frame. It repeats side by side.

- **Size:** 4.00 m wide, 0.34 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-window.glb`, `facade-window.html` (viewer), `facade-window.blend`, `scripts/build.py`, `renders/`.

**Parts:** `surround`, `surround_step`, `wall`, `window_frame`, `window_glass`.

**To recolor:** stone is `stone_cream`. frame is `render_taupe`. glass is `glass_blue`. All materials: `render_taupe`, `stone_cream`, `metal_dark`, `glass_blue`.

**Guessed:** window size.

**Checks:** `check_item.py` passes (5 parts, 1,036 triangles, 0.34 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dec 31: the wall got real stone in place of plain colour. The frame has a second step. The window frames go 2 mm into the wall, so no line of light shows round them.
