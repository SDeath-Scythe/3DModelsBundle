# Wall air conditioner

A white air conditioner for high on the wall, with a dark outlet, louvres and a small display that shows 22 degrees.

- **Size:** 0.90 m wide, 0.22 m deep, 0.30 m high.
- **Origin:** middle of the lower edge; the back is on y = 0 and it comes forward into the room. Hang it 2.18 m up, below the ceiling edge.
- **Files:** `split-ac.glb`, `split-ac.html` (viewer), `split-ac.blend`, `scripts/build.py`, `renders/`.

**Parts:** `display`, `end_cap_left`, `end_cap_right`, `fins`, `flap_*_blade` (2), `flap_*` (2), `front_panel`, `panel_seam`, `shell_back`, `top_grille`.

**To recolor:** All materials: `light_display`, `plastic_white`, `plastic_grey`, `plastic_louvre`, `plastic_dark`.

**Guessed:** inside of the vent and the pipe side. No brand.

**Checks:** `check_item.py` passes (10 parts, 2,132 triangles, 0.10 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The louvres were hidden inside the body and are now dark and visible.
