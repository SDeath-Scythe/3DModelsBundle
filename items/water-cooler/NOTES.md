# Water cooler

A white floor unit with a blue water bottle, a cold tap and a hot tap over a drip tray.

- **Size:** 0.31 m wide, 0.35 m deep, 1.37 m high.
- **Origin:** on the floor in the middle of the item. The taps face the front.
- **Files:** `water-cooler.glb`, `water-cooler.html` (viewer), `water-cooler.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `tap_lever_cold` and `tap_lever_hot` each turn 14 degrees to pour.

**Parts:** `bay_panel`, `bottle`, `bottle_seat`, `cabinet`, `collar`, `cooling_grid`, `drip_grid`, `drip_tray`, `finger_pull`, `foot_*` (4), `front_panel`, `grid_post_*` (4), `head`, `light_*` (3), `lower_panel`, `mark_cold`, `mark_hot`, `tap_bay`, `tap_body_cold`, `tap_body_hot`, `tap_collar_cold`, `tap_collar_hot`, `tap_lever_cold_paddle`, `tap_lever_cold`, `child_catch`, `tap_lever_hot_paddle`, `tap_lever_hot`, `tap_spout_cold`, `tap_spout_hot`, `tap_stem_cold`, `tap_stem_hot`, `top_cover`, `water`.

**To recolor:** All materials: `plastic_grey`, `bottle_blue`, `plastic_dark`, `plastic_white`, `light_green`, `light_red`, `plastic_blue`, `plastic_red`, `water_blue`.

**Guessed:** the lower half, the sides and the back. No brand.

**Checks:** `check_item.py` passes (39 parts, 14,712 triangles, 0.51 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The bottle now rests in its collar, a cup fits under the taps, and the lower door has a real finger pull.
