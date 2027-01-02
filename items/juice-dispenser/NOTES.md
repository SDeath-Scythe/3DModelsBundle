# Juice dispenser

Two clear tanks of orange and red hibiscus juice on a steel stand, each with its own tap and a lid that lifts off.

- **Size:** 0.48 m wide, 0.38 m deep, 0.58 m high.
- **Origin:** under the stand, middle.
- **Files:** `juice-dispenser.glb`, `juice-dispenser.html` (viewer), `juice-dispenser.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The lids and the tap levers are separate parts.

**Parts:** `base`, `bed`, `drip_grid`, `drip_pan`, `foot_*` (4), `post_left`, `post_right`, `sign_hibiscus`, `sign_orange`, `cooling_tube_hibiscus`, `juice_hibiscus`, `lever_hibiscus_arm`, `lever_hibiscus_ball`, `lever_hibiscus`, `lid_hibiscus_knob`, `lid_hibiscus_plate`, `lid_hibiscus`, `tank_hibiscus_wall`, `tap_hibiscus_body`, `tap_hibiscus_collar`, `tap_hibiscus_pipe`, `tank_hibiscus`, `cooling_tube_orange`, `juice_orange`, `lever_orange_arm`, `lever_orange_ball`, `lever_orange`, `lid_orange_knob`, `lid_orange_plate`, `lid_orange`, `tank_orange_wall`, `tap_orange_body`, `tap_orange_collar`, `tap_orange_pipe`, `tank_orange`, `word_hibiscus`, `word_orange`.

**To recolor:** left juice is `juice_orange`. right juice is `juice_red`. All materials: `metal_silver`, `plastic_black`, `card_white`, `cooling_tube`, `juice_red`, `glass_clear`, `juice_orange`, `print_dark`.

**Guessed:** the whole piece.

**Checks:** `check_item.py` passes (34 parts, 12,748 triangles, 0.47 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The base is deeper, so the taps drip on the grid. The names of the juices are on the tanks.
