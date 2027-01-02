# Bedside reading lamp

A small white spotlight on a curved arm, fixed to the wall beside a bed. The head turns to the page.

- **Size:** 0.09 m wide, 0.15 m deep, 0.18 m high.
- **Origin:** at the middle of the wall plate; the back is on y = 0 and it comes forward into the room.
- **Files:** `reading-lamp.glb`, `reading-lamp.html` (viewer), `reading-lamp.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `lamp_head` tilts and turns.

**Parts:** `arm`, `arm_collar`, `head_slots`, `head_tube`, `led`, `reflector`, `head_axis`, `swivel_ball`, `lamp_head`, `switch_button`, `switch_ring`, `wall_plate`.

**To recolor:** All materials: `metal_silver`, `plastic_dark`, `metal_white`, `light_warm`.

**Guessed:** size and the wall plate.

**Checks:** `check_item.py` passes (10 parts, 4,372 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The first review expected a fabric shade. The reference shows a white metal spotlight, so the design stays.
