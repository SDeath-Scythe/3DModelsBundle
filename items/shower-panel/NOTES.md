# Fixed shower side panel

The fixed glass side of a shower. It runs from the wall to the post of `shower-screen` and closes the corner.

- **Size:** 0.76 m wide, 0.03 m deep, 1.91 m high.
- **Origin:** on the floor, middle, on the line of the glass.
- **Files:** `shower-panel.glb`, `shower-panel.html` (viewer), `shower-panel.blend`, `scripts/build.py`, `renders/`.

**Parts:** `bottom_channel`, `edge_seal`, `glass`, `glass_clamp_*` (2), `top_bar`, `wall_channel`.

**To recolor:** All materials: `metal_chrome`, `rubber_clear`, `glass_clear`.

**Guessed:** length and fixings.

**Checks:** `check_item.py` passes (7 parts, 1,000 triangles, 0.04 MB) and the viewer test passes. Reviews are in `reviews/`.
