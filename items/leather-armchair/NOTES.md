# Leather armchair

A black leather armchair with a buttoned back cushion, padded arms and slim chrome legs. It goes with `leather-sofa`.

- **Size:** 0.92 m wide, 0.83 m deep, 0.81 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `leather-armchair.glb`, `leather-armchair.html` (viewer), `leather-armchair.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm_left`, `arm_pad_left`, `arm_pad_right`, `arm_right`, `back_cushion_*`, `back_frame`, `base`, `button_*_*` (6), `leg_*` (4), `leg_plate_*` (4), `leg_plate_b_*` (4), `seat_*`.

**To recolor:** leather is `leather_black`. All materials: `leather_black`, `metal_chrome`.

**Guessed:** the back side and the underside.

**Checks:** `check_item.py` passes (26 parts, 18,820 triangles, 0.54 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The back cushion had sharp corners and floated above the seat. It is rounded now and rests on it.
