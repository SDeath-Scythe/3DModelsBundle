# Serving counter with heat lamps

The steel counter where the cooks hand over the plates: a warm cupboard below, a shelf with two copper heat lamps above, and a rail of order slips.

- **Size:** 1.80 m wide, 0.60 m deep, 1.46 m high.
- **Origin:** on the floor in the middle. The cooks stand at +Y, the waiters at -Y.
- **Files:** `serving-pass.glb`, `serving-pass.html` (viewer), `serving-pass.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_a` and `door_b` slide.

**Parts:** `base`, `body_floor`, `body_front`, `body_inner_shelf`, `body_left`, `body_right`, `body_roof`, `door_a_grip`, `door_a_panel`, `door_a`, `door_b_grip`, `door_b_panel`, `door_b`, `door_track_*` (2), `foot_*` (4), `lamp_*_bulb` (2), `lamp_*_shade` (2), `lamp_*_stem` (2), `lamp_rail`, `plate_*_*` (30), `post_left_a`, `post_left_b`, `post_right_a`, `post_right_b`, `shelf`, `slip_*` (6), `slip_*_lines` (6), `slip_rail`, `top`, `under_top`.

**To recolor:** All materials: `metal_dark`, `steel_brushed`, `plastic_black`, `lamp_warm`, `metal_copper`, `ceramic_white`, `paper_white`, `ink`.

**Guessed:** the design. It is our own, not from a photo.

**Checks:** `check_item.py` passes (74 parts, 32,224 triangles, 0.92 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Behind the sliding doors was solid steel. The counter is now hollow, with a shelf.
