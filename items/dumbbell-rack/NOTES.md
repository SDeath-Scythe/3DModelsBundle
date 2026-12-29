# Dumbbell rack

A small dumbbell tower with six pairs of black hex dumbbells, heavy at the bottom and light at the top.

- **Size:** 0.42 m wide, 0.44 m deep, 1.13 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `dumbbell-rack.glb`, `dumbbell-rack.html` (viewer), `dumbbell-rack.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** each dumbbell is its own group (`dumbbell_front_1` to `dumbbell_back_6`) and lifts out of its hooks.

**Parts:** `base_plate`, `bolt_*_left` (4), `bolt_*_right` (4), `dumbbell_back_*_disc_left` (6), `dumbbell_back_*_disc_right` (6), `dumbbell_back_*_handle` (6), `dumbbell_back_*_head_left` (6), `dumbbell_back_*_head_right` (6), `dumbbell_back_*` (6), `dumbbell_front_*_disc_left` (6), `dumbbell_front_*_disc_right` (6), `dumbbell_front_*_handle` (6), `dumbbell_front_*_head_left` (6), `dumbbell_front_*_head_right` (6), `dumbbell_front_*` (6), `foot_*` (4), `side_plate_left`, `side_plate_right`, `spacer_*` (4), `top_plate`.

**To recolor:** rack is `steel_dark`. All materials: `steel_dark`, `metal_chrome`, `disc_grey`, `rubber_black`, `plastic_black`.

**Guessed:** the hook shape and the sizes. The dumbbells carry no numbers.

**Checks:** `check_item.py` passes (80 parts, 15,088 triangles, 0.59 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The dumbbells sit on their hooks, and their discs have a colour of their own.
