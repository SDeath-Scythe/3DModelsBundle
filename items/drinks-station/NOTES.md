# Drinks cabinet

A walnut cabinet with a marble top, where `coffee-machine` and `juice-dispenser` stand. It has three drawers, and three doors with plates and bowls behind them.

- **Size:** 1.42 m wide, 0.59 m deep, 0.90 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `drinks-station.glb`, `drinks-station.html` (viewer), `drinks-station.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** The three doors open in the viewer.

**Parts:** `back`, `bottom`, `bowls_*` (6), `door_left_handle`, `door_left_panel`, `door_left`, `door_middle_handle`, `door_middle_panel`, `door_middle`, `door_right_handle`, `door_right_panel`, `door_right`, `drawer_left_bottom`, `drawer_left_end`, `drawer_left_front`, `drawer_left_handle`, `drawer_left_side_left`, `drawer_left_side_right`, `drawer_left`, `drawer_middle_bottom`, `drawer_middle_end`, `drawer_middle_front`, `drawer_middle_handle`, `drawer_middle_side_left`, `drawer_middle_side_right`, `drawer_middle`, `drawer_right_bottom`, `drawer_right_end`, `drawer_right_front`, `drawer_right_handle`, `drawer_right_side_left`, `drawer_right_side_right`, `drawer_right`, `plates_*` (5), `plinth`, `shelf_left`, `shelf_middle`, `shelf_right`, `stone_top`, `top_rail`, `upright_*` (4).

**To recolor:** marble is `marble_cream`. All materials: `wood_walnut_inside`, `wood_walnut`, `china_white`, `metal_silver`, `plinth_black`, `marble_cream`.

**Guessed:** the whole piece. Its top is .90 m high.

**Checks:** `check_item.py` passes (47 parts, 78,288 triangles, 2.81 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The doors open clear of the cupboard, and the marble top covers the fronts.
