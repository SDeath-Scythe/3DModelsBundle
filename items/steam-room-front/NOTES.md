# Steam room front

The glass front of a steam room in a black frame, 2.40 m wide and 2.70 m high, with a glass door with a brass handle in the middle.

- **Size:** 2.40 m wide, 0.12 m deep, 2.70 m high.
- **Origin:** on the floor, middle, half way through the glass. The hammam side is the front.
- **Files:** `steam-room-front.glb`, `steam-room-front.html` (viewer), `steam-room-front.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door` turns on its hinges.

**Parts:** `door_clear`, `door_frosted`, `handle_foot_in_high`, `handle_foot_in_low`, `handle_foot_out_high`, `handle_foot_out_low`, `handle_in`, `handle_out`, `hinge_*` (3), `door`, `foot_left`, `foot_right`, `frame_cross`, `frame_left`, `frame_right`, `frame_top`, `pane_left_clear`, `pane_left_frosted`, `pane_right_clear`, `pane_right_frosted`, `pane_top`, `post_left`, `post_right`.

**To recolor:** brass is `brass_polished`. All materials: `glass_clear`, `glass_frosted`, `brass_polished`, `steel_bronze`.

**Guessed:** height of the frosting, hinges and handles.

**Checks:** `check_item.py` passes (24 parts, 2,104 triangles, 0.09 MB) and the viewer test passes. Reviews are in `reviews/`.
