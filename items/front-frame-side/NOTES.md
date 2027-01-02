# White frame side

Upright side of the plastered frame round a glass front, with a line of warm light on its inner edge.

- **Size:** 0.64 m wide, 0.75 m deep, 3.40 m high.
- **Origin:** foot of the piece, on the edge beside the glass (x = 0); it goes out to the left. Flip it for the right side.
- **Files:** `front-frame-side.glb`, `front-frame-side.html` (viewer), `front-frame-side.blend`, `scripts/build.py`, `renders/`.

**Parts:** `frame`, `light_line`, `light_rail`.

**To recolor:** plaster is `render_white`, light is `light_warm`. All materials: `render_white`, `light_warm`, `steel_brushed`.

**Guessed:** the width and how steep the slope is.

**Checks:** `check_item.py` passes (3 parts, 44 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.
