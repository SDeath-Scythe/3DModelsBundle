# Bedside table

A walnut bedside table with one drawer that slides open, a silver bar handle and an open shelf below.

- **Size:** 0.46 m wide, 0.45 m deep, 0.52 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `bedside-table.glb`, `bedside-table.html` (viewer), `bedside-table.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `drawer` slides out 0.25 m (three.js +Z).

**Parts:** `back`, `drawer_back`, `drawer_bottom`, `drawer_front`, `drawer_runner_left`, `drawer_runner_right`, `drawer_side_left`, `drawer_side_right`, `handle_bar`, `handle_post_left`, `handle_post_right`, `drawer`, `drawer_divider`, `glide_left_*` (2), `glide_right_*` (2), `shelf`, `side_left`, `side_right`, `top`.

**To recolor:** wood is `wood_walnut`. All materials: `wood_walnut_inside`, `wood_walnut`, `metal_silver`, `plastic_black`.

**Guessed:** the inside of the drawer and the handle size.

**Checks:** `check_item.py` passes (20 parts, 2,108 triangles, 0.33 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** Made 2 cm narrower so it fits between the bed and the end of the headboard.
