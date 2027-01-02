# Hood dishwasher

A restaurant dishwasher: the hood lifts, and a rack of plates slides through from one side to the other.

- **Size:** 0.78 m wide, 0.82 m deep, 1.62 m high.
- **Origin:** at the back, in the middle; the back is on y = 0 and it comes forward.
- **Files:** `pass-dishwasher.glb`, `pass-dishwasher.html` (viewer), `pass-dishwasher.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `hood` slides up.

**Parts:** `back_column`, `body`, `button_*` (3), `controls`, `display`, `front`, `hood_handle`, `hood_lug_l`, `hood_lug_r`, `hood_shell`, `hood`, `leg_*` (4), `plate_*` (7), `rack`, `rim`, `runners`.

**To recolor:** All materials: `steel_brushed`, `light_on`, `metal_dark`, `display_lit`, `plastic_black`, `ceramic_white`, `rack_blue`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (26 parts, 12,564 triangles, 0.46 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hood was built half lifted. It now starts closed and lifts clear of the rack.
