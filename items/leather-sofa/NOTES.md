# Two seat leather sofa

A black leather sofa for two with buttoned back cushions, padded arms and slim chrome legs.

- **Size:** 1.64 m wide, 0.83 m deep, 0.81 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `leather-sofa.glb`, `leather-sofa.html` (viewer), `leather-sofa.blend`, `scripts/build.py`, `renders/`.

**Parts:** `arm_left`, `arm_pad_left`, `arm_pad_right`, `arm_right`, `back_cushion_*` (2), `back_frame`, `base`, `button_*_*` (12), `leg_*` (4), `leg_plate_*` (4), `leg_plate_b_*` (4), `seat_*` (2).

**To recolor:** leather is `leather_black`. All materials: `leather_black`, `metal_chrome`.

**Guessed:** the back side and the underside.

**Checks:** `check_item.py` passes (34 parts, 30,000 triangles, 0.75 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The back cushions had sharp corners and floated above the seat. They are rounded now and rest on it.
