# Terrace ceiling panel

White outside ceiling section, 2.4 m square, with four small recessed downlights.

- **Size:** 240.0 cm wide, 240.0 cm deep, 6.3 cm high.
- **Origin:** middle; the visible face is z = 0 and it goes up from there.
- **Files:** `soffit-panel.glb`, `soffit-panel.html` (viewer), `soffit-panel.blend`, `scripts/build.py`, `renders/`.

**Parts:** `light_*` (4), `light_cap_*` (4), `light_ring_*` (4), `panel`.

**To recolor:** plaster is `render_white`, light is `light_warm`. All materials: `light_warm`, `steel_brushed`, `render_white`.

**Guessed:** the number of lights.

**Checks:** `check_item.py` passes (13 parts, 3,840 triangles, 0.20 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** each light hole is closed at the top.
