# Frameless glass pane

Floor-to-ceiling pane of blue-tinted glass on a low white sill, with a thin black joint at the sides.

- **Size:** 1.60 m wide, 0.21 m deep, 3.40 m high.
- **Origin:** foot of the sill, middle; the outside face of the sill is y = 0. Panes stand side by side every 1.60 m.
- **Files:** `front-glass.glb`, `front-glass.html` (viewer), `front-glass.blend`, `scripts/build.py`, `renders/`.

**Parts:** `channel_high_back`, `channel_high_front`, `channel_low_back`, `channel_low_front`, `glass`, `joint_left`, `joint_right`, `sill`, `sill_cap`.

**To recolor:** glass is `glass_tint`, sill is `render_white`. All materials: `metal_black`, `glass_tint`, `render_white`, `steel_brushed`.

**Guessed:** the height of the sill and the thickness of the glass.

**Checks:** `check_item.py` passes (9 parts, 492 triangles, 0.08 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the side joints go from sill to ceiling and the channels hold the glass.
