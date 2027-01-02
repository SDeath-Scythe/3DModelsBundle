# Rooftop cooling machine

A large white machine for a flat roof that makes the cold air for the whole hotel, with dark side grilles and two fans on top that turn.

- **Size:** 2.32 m wide, 1.23 m deep, 1.43 m high.
- **Origin:** on the floor, in the middle; the service door looks to the front.
- **Files:** `rooftop-cooler.glb`, `rooftop-cooler.html` (viewer), `rooftop-cooler.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Both fans turn.

**Parts:** `base_back`, `base_front`, `base_left`, `base_right`, `cooler_back_*` (2), `cooler_back_*_dark` (2), `cooler_front_*` (2), `cooler_front_*_dark` (2), `cooler_left`, `cooler_left_dark`, `cooler_right`, `cooler_right_dark`, `data_plate`, `fan_*_blades` (2), `fan_*_hub` (2), `fan_*` (2), `fan_*_guard` (2), `fan_*_ring` (2), `fan_*_spoke_*` (16), `fan_*_well` (2), `house`, `main_switch`, `main_switch_knob`, `mid_post_back`, `pad_*_*` (6), `pipe_*` (2), `post_*_*` (4), `rail_*` (2), `service_door`, `service_handle`, `service_screws`, `top`, `words`.

**To recolor:** house is `steel_light`. All materials: `steel_light`, `aluminium`, `rubber_black`, `zinc`, `steel_grey`, `steel_dark`, `steel_black`, `stop_red`, `concrete`, `copper`.

**Guessed:** everything; it is no brand's machine.

**Checks:** `check_item.py` passes (66 parts, 23,392 triangles, 0.91 MB) and the viewer test passes. Reviews are in `reviews/`.
