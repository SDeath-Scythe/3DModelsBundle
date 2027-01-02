# Sauna cabin

A light timber cabin, 2.10 m wide and 1.80 m deep, with a glass front and a door that opens. `sauna-bench` and `sauna-heater` go inside.

- **Size:** 2.16 m wide, 1.86 m deep, 2.15 m high.
- **Origin:** on the floor in the middle of the item.
- **Files:** `sauna-cabin.glb`, `sauna-cabin.html` (viewer), `sauna-cabin.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door` turns on its hinges, out of the cabin.

**Parts:** `base`, `ceiling`, `door_glass`, `handle_foot_in_high`, `handle_foot_in_low`, `handle_foot_out_high`, `handle_foot_out_low`, `handle_in`, `handle_out`, `hinge_*` (2), `door`, `door_post_left`, `door_post_right`, `duckboard`, `duckboard_runners`, `floor`, `front_beam`, `pane_left`, `pane_right`, `post_*` (4), `roof`, `sill_left`, `sill_right`, `wall_back`, `wall_left`, `wall_right`.

**To recolor:** wood is `wood_spa`. All materials: `shadow_dark`, `wood_spa`, `glass_bronze`, `steel_dark`.

**Guessed:** size, boards and the handle.

**Checks:** `check_item.py` passes (29 parts, 5,816 triangles, 0.45 MB) and the viewer test passes. Reviews are in `reviews/`.
