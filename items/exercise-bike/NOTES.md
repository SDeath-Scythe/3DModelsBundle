# Exercise bike

An upright white gym bike with a black saddle, foot straps and a small screen. The pedals turn.

- **Size:** 0.49 m wide, 0.98 m deep, 1.25 m high.
- **Origin:** on the floor in the middle of the item. The handlebar is at the front.
- **Files:** `exercise-bike.glb`, `exercise-bike.html` (viewer), `exercise-bike.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `cranks` turns the pedals.

**Parts:** `base_beam`, `body`, `console`, `console_key_*` (3), `console_screen`, `crank_arm_left`, `crank_arm_right`, `crank_axle`, `crank_hub_left`, `crank_hub_right`, `pedal_left`, `pedal_pin_left`, `pedal_pin_right`, `pedal_right`, `pedal_strap_left`, `pedal_strap_right`, `cranks`, `flywheel_cover_left`, `flywheel_cover_right`, `foot_bar_back`, `foot_bar_front`, `foot_cap_back_left`, `foot_cap_back_right`, `foot_cap_front_left`, `foot_cap_front_right`, `front_post`, `grip_left`, `grip_right`, `handlebar`, `post_collar`, `saddle`, `seat_knob`, `seat_post`, `seat_post_sleeve`, `seat_slide`, `stripe_left`, `stripe_right`.

**To recolor:** body is `body_white`. All materials: `metal_silver`, `body_white`, `plastic_black`, `accent_red`, `screen`, `grip_black`, `saddle_black`.

**Guessed:** the console, the pedal straps and the parts under the shell. No brand.

**Checks:** `check_item.py` passes (38 parts, 13,204 triangles, 0.46 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The console faces the rider now, and the saddle, the side cover and the front post have no gaps.
