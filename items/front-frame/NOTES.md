# White frame section

Plastered frame along the top of a building front, with a sloping inner side and a line of warm light.

- **Size:** 3.20 m wide, 0.75 m deep, 2.30 m high.
- **Origin:** foot of the section, middle; the glass line is y = 0 and the frame comes forward from it. Sections stand side by side every 3.20 m.
- **Files:** `front-frame.glb`, `front-frame.html` (viewer), `front-frame.blend`, `scripts/build.py`, `renders/`.

**Parts:** `frame`, `light_line`, `light_rail`.

**To recolor:** plaster is `render_white`, light is `light_warm`. All materials: `render_white`, `light_warm`, `steel_brushed`.

**Guessed:** the height, the depth and how steep the slope is.

**Checks:** `check_item.py` passes (3 parts, 52 triangles, 0.06 MB) and the viewer test passes. Reviews are in `reviews/`.
