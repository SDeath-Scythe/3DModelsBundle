# Outside wall section with a tall glass strip

An outside wall section, four floors high, with one tall strip of blue glass.

- **Size:** 4.00 m wide, 0.37 m deep, 12.80 m high.
- **Origin:** on the floor line z = 0, middle; the outer face of the wall is on y = 0 and looks to the front. The wall goes back from it.
- **Files:** `facade-strip.glb`, `facade-strip.html` (viewer), `facade-strip.blend`, `scripts/build.py`, `renders/`.

**Parts:** `strip_bar_h*` (7), `strip_bar_v*`, `strip_frame`, `strip_glass`, `surround`, `wall`.

**To recolor:** wall is `render_cream`. panel is `render_grey`. glass is `glass_blue`. All materials: `metal_dark`, `glass_blue`, `render_grey`, `render_cream`.

**Guessed:** the bars.

**Checks:** `check_item.py` passes (12 parts, 1,580 triangles, 0.11 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The window frames now go 2 mm into the wall, so no line of light shows round them.
