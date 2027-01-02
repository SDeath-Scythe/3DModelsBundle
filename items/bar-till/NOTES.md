# Till

A black till for the bar with a touch screen and a receipt printer on top of the cash drawer. The drawer opens.

- **Size:** 0.41 m wide, 0.42 m deep, 0.37 m high.
- **Origin:** on the counter, in the middle; the staff stand in front of it.
- **Files:** `bar-till.glb`, `bar-till.html` (viewer), `bar-till.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The drawer opens.

**Parts:** `drawer_front`, `drawer_grip`, `drawer_lock`, `drawer`, `drawer_case`, `foot_*` (4), `printer`, `printer_slot`, `receipt`, `bar`, `bill`, `key_*_*` (12), `line_*` (5), `page`, `pay`, `screen_case`, `screen_glass`, `sum_*` (5), `screen`, `stand_foot`, `stand_neck`.

**To recolor:** case is `till_dark`. All materials: `till_dark`, `steel_brushed`, `rubber_black`, `receipt_paper`, `screen_2b2c30`, `screen_ffffff`, `screen_c9861a`, `screen_3f7f95`, `screen_a5641f`, `screen_b3372c`, `screen_5c8f2c`, `screen_7a4f8a`, `screen_8a8c90`, `screen_f4f1ea`, `screen_2f8a56`, `till_light`, `screen_dark`.

**Guessed:** size and the picture on the screen.

**Checks:** `check_item.py` passes (41 parts, 2,188 triangles, 0.12 MB) and the viewer test passes. Reviews are in `reviews/`.
