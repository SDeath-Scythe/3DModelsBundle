# Apartment kitchen

A 2.4 m wide kitchen for an apartment in black gloss with silver lines: a sink, a hob, drawers, wall cupboards and a white hood.

- **Size:** 2.40 m wide, 0.63 m deep, 2.69 m high.
- **Origin:** on the floor, middle; the back is on y = 0.
- **Files:** `kitchen-units.glb`, `kitchen-units.html` (viewer), `kitchen-units.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_base_*` and `door_wall_*` turn on their hinge lines, `drawer_1` to `drawer_3` slide 0.38 m, and `tap_lever` turns.

**Parts:** `base_*_back` (4), `base_*_floor` (4), `base_*_side_left` (4), `base_*_side_right` (4), `door_base_*_front` (3), `door_base_*_handle` (3), `door_base_*_handle_post_*` (6), `door_base_*_line` (3), `door_base_*` (3), `door_wall_*_front` (3), `door_wall_*_handle` (3), `door_wall_*_handle_post_*` (6), `door_wall_*_line_*` (6), `door_wall_*` (3), `drawer_*_base` (3), `drawer_*_end` (3), `drawer_*_front` (3), `drawer_*_handle` (3), `drawer_*_handle_post_*` (6), `drawer_*_line` (3), `drawer_*_side_left` (3), `drawer_*_side_right` (3), `drawer_*` (3), `hob_glass`, `hob_knob_*` (4), `hob_ring_*` (4), `hood_button_*` (3), `hood_canopy`, `hood_chimney`, `hood_filter`, `plinth`, `sink_bowl`, `sink_drain`, `sink_floor`, `tap_base`, `tap_lever_arm`, `tap_lever_hub`, `tap_lever`, `tap_spout`, `upstand`, `wall_unit_*_back` (3), `wall_unit_*_floor` (3), `wall_unit_*_roof` (3), `wall_unit_*_shelf` (3), `wall_unit_*_side_left` (3), `wall_unit_*_side_right` (3), `worktop`.

**To recolor:** fronts is `gloss_black`. All materials: `laminate_dark`, `gloss_black`, `metal_silver`, `glass_black`, `metal_white`, `metal_steel`, `granite_black`.

**Guessed:** the inside, the hob model and the drawer layout. The reference shows an L shape, and ours is one straight run.

**Checks:** `check_item.py` passes (119 parts, 11,748 triangles, 0.49 MB) and the viewer test passes. Reviews are in `reviews/`.
