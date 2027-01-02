# Security camera screen

A black wall screen with the pictures of six security cameras, such as the front door, the lift and the car park, for the front office.

- **Size:** 1.10 m wide, 0.05 m deep, 0.64 m high.
- **Origin:** on the wall: the back is on y = 0 and the middle of the screen on z = 0.
- **Files:** `camera-screen.glb`, `camera-screen.html` (viewer), `camera-screen.blend`, `scripts/build.py`, `renders/`.

**Parts:** `car_*` (3), `entrance_glass`, `mount`, `name_*` (6), `rec_*` (6), `roof_machine`, `shell`, `view_*_far` (6), `view_*_floor` (6), `view_*_left` (6), `view_*_right` (6), `view_*_top` (6), `view_*_door` (3).

**To recolor:** All materials: `view_shape`, `view_car`, `view_car2`, `view_door_light`, `steel_dark`, `view_words`, `glow_red`, `screen_black`, `view_b1`, `view_f1`, `view_w1`, `view_sky`, `view_b2`, `view_f2`, `view_w2`, `view_b3`, `view_f3`, `view_w3`.

**Guessed:** the pictures are drawn; they show no real place.

**Checks:** `check_item.py` passes (52 parts, 4,256 triangles, 0.24 MB) and the viewer test passes. Reviews are in `reviews/`.
