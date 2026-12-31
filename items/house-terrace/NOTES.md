# Three houses in a row

Three houses joined in a row, each with its own colour, door and height. It is for the background, so it is empty inside.

- **Size:** 18.30 m wide, 10.25 m deep, 12.24 m high.
- **Origin:** on the ground in the middle of the item. The doors face the front.
- **Files:** `house-terrace.glb`, `house-terrace.html` (viewer), `house-terrace.blend`, `scripts/build.py`, `renders/`.

**Parts:** `door_a_*`, `door_b_*`, `door_c_*`, `glass_blue_*` (3), `metal_dark_*` (3), `render_cream_*`, `render_rose_*`, `render_white_*`, `trim_white_*` (3).

**To recolor:** right house is `render_rose`. left house is `render_cream`. All materials: `door_a`, `door_b`, `door_c`, `glass_blue`, `metal_dark`, `render_cream`, `render_rose`, `render_white`, `trim_white`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (15 parts, 2,688 triangles, 0.25 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The balcony had no door. It has one now.
