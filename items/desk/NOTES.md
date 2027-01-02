# Writing desk

A walnut writing desk for a hotel room, with a side panel on the left, three drawers on the right that slide open, and a hole for cables in the top.

- **Size:** 1.20 m wide, 0.53 m deep, 0.75 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `desk.glb`, `desk.html` (viewer), `desk.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `drawer_1` to `drawer_3` slide out 0.30 m (three.js +Z).

**Parts:** `cable_cap`, `cable_grommet`, `drawer_*_back` (3), `drawer_*_bottom` (3), `drawer_*_front` (3), `drawer_*_handle_bar` (3), `drawer_*_handle_post_left` (3), `drawer_*_handle_post_right` (3), `drawer_*_runner_left` (3), `drawer_*_runner_right` (3), `drawer_*_side_left` (3), `drawer_*_side_right` (3), `drawer_*` (3), `front_rail`, `glide_left_*` (2), `glide_middle_*` (2), `glide_right_*` (2), `modesty_panel`, `side_left`, `side_middle`, `side_right`, `top`, `unit_back`, `unit_bottom`, `unit_plinth`.

**To recolor:** wood is `wood_walnut`. All materials: `plastic_black`, `metal_silver`, `wood_walnut_inside`, `wood_walnut`.

**Guessed:** inside of the drawers and the back panel.

**Checks:** `check_item.py` passes (47 parts, 5,512 triangles, 0.45 MB) and the viewer test passes. Reviews are in `reviews/`.
