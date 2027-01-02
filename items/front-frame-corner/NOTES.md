# White frame corner

Corner of the plastered frame round a glass front, where the sloping top meets the sloping side.

- **Size:** 0.64 m wide, 0.75 m deep, 2.30 m high.
- **Origin:** foot of the piece, on the edge that meets the top section (x = 0); it goes out to the left. Flip it for the right corner.
- **Files:** `front-frame-corner.glb`, `front-frame-corner.html` (viewer), `front-frame-corner.blend`, `scripts/build.py`, `renders/`.

**Parts:** `frame`, `light_line_side`, `light_line_turn`, `light_rail_side`.

**To recolor:** plaster is `render_white`, light is `light_warm`. All materials: `render_white`, `light_warm`, `steel_brushed`.

**Guessed:** the width and how steep the slope is.

**Checks:** `check_item.py` passes (4 parts, 64 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the line of light turns the corner without a break, and its rail goes all the way up.
