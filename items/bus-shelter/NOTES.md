# Bus stop with a shelter

A bus stop with a dark steel frame, glass walls, a wooden seat, a lit panel with a line map and a round bus sign on its own pole.

- **Size:** 3.90 m wide, 1.65 m deep, 3.10 m high.
- **Origin:** on the ground in the middle of the item. The road side is the front.
- **Files:** `bus-shelter.glb`, `bus-shelter.html` (viewer), `bus-shelter.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm_*` (3), `foot_*` (3), `glass_back_*` (2), `glass_side`, `map_in_*` (3), `map_out_*` (3), `panel_case`, `panel_face_in`, `panel_face_out`, `panel_foot`, `panel_leg`, `panel_word_in`, `panel_word_out`, `post_*` (3), `post_side`, `rail_*_*` (4), `rail_side_*` (2), `roof`, `roof_light`, `seat_arm_*` (2), `seat_leg_*` (2), `seat_slat_*` (4), `sign_bus_in`, `sign_bus_out`, `sign_disc_in`, `sign_disc_out`, `sign_foot`, `sign_pole`, `sign_rim_in`, `sign_rim_out`, `sign_wheel_in`, `sign_wheel_out`, `sign_window_in`, `sign_window_out`.

**To recolor:** steel is `metal_charcoal`. seat is `wood_honey`. All materials: `metal_charcoal`, `glass_tint`, `line_red`, `line_blue`, `line_green`, `panel_lit`, `light_warm`, `wood_honey`, `sign_white`, `sign_blue`, `metal_galvanised`.

**Guessed:** the map and the panel. No bus company.

**Checks:** `check_item.py` passes (54 parts, 6,332 triangles, 0.39 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The bus sign is on a pole of its own, and the panel stands on a leg and no longer floats.
