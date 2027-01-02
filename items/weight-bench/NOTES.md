# Weight bench

A black padded bench on a silver frame, with its back tipped up and four foam rollers to hold the legs.

- **Size:** 0.57 m wide, 1.29 m deep, 0.94 m high.
- **Origin:** on the floor in the middle of the item. The leg rollers are at the front.
- **Files:** `weight-bench.glb`, `weight-bench.html` (viewer), `weight-bench.blend`, `scripts/build.py`, `renders/`.

**Parts:** `back_post`, `back_pad`, `back_plate`, `back_rail_left`, `back_rail_right`, `prop_pin`, `backrest`, `foot_bar_back`, `foot_bar_front`, `foot_cap_back_left`, `foot_cap_back_right`, `foot_cap_front_left`, `foot_cap_front_right`, `front_post`, `hinge_pin`, `leg_post`, `notch_plate`, `notch_plate_*`, `prop_bar`, `prop`, `prop_foot`, `roller_bar_bottom`, `roller_bar_top`, `roller_bottom_left`, `roller_bottom_right`, `roller_cap_bottom_left`, `roller_cap_bottom_right`, `roller_cap_top_left`, `roller_cap_top_right`, `roller_top_left`, `roller_top_right`, `seat_pad`, `seat_plate`, `spine`, `top_beam`.

**To recolor:** pads is `leather_black`. frame is `steel_grey`. All materials: `steel_grey`, `leather_black`, `plastic_black`, `metal_chrome`, `grip_black`.

**Guessed:** the prop behind the back and the hinge.

**Checks:** `check_item.py` passes (33 parts, 6,992 triangles, 0.27 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The top beam reaches the front post, the posts no longer share a face with the beam, the seat rests on its beam, and the leather is smoother.
