# Outside wall section with one window

An outside wall section, one floor high, with one sliding window in a white stone surround and a bronze grille under it. It repeats side by side.

- **Size:** 2.40 m wide, 0.39 m deep, 3.20 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-one-window.glb`, `facade-one-window.html` (viewer), `facade-one-window.blend`, `scripts/build.py`, `renders/`.

**Parts:** `hood`, `sill`, `surround`, `under_panel`, `under_rib_*` (4), `wall`, `window_bar_v*`, `window_frame`, `window_glass`.

**To recolor:** stone is `stone_cream`. trim is `render_white`. bronze is `metal_bronze`. glass is `glass_blue`. All materials: `render_white`, `render_taupe`, `metal_bronze`, `stone_cream`, `metal_dark`, `glass_blue`.

**Guessed:** window layout behind the glass.

**Checks:** `check_item.py` passes (12 parts, 812 triangles, 0.35 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Dec 31: the wall got real stone in place of plain colour. The window got a surround, a hood, a sill and the grille, and the sides of the opening are white. The window frames go 2 mm into the wall, so no line of light shows round them.
