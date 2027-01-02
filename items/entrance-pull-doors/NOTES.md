# Glass entrance doors

Entrance with two tall glass leaves and long round steel pull bars, in a white outside wall section.

- **Size:** 2.40 m wide, 0.25 m deep, 3.90 m high.
- **Origin:** on the ground, middle; the outside face is on y = 0 and the wall goes back from it.
- **Files:** `entrance-pull-doors.glb`, `entrance-pull-doors.html` (viewer), `entrance-pull-doors.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Open the left door. Open the right door.

**Parts:** `bar_left_inside`, `bar_left_inside_foot_high`, `bar_left_inside_foot_low`, `bar_left_outside`, `bar_left_outside_foot_high`, `bar_left_outside_foot_low`, `bar_right_inside`, `bar_right_inside_foot_high`, `bar_right_inside_foot_low`, `bar_right_outside`, `bar_right_outside_foot_high`, `bar_right_outside_foot_low`, `door_left`, `door_right`, `frame`, `glass_left`, `glass_right`, `pivot_left`, `pivot_right`, `rail_left_high`, `rail_left_low`, `rail_right_high`, `rail_right_low`, `threshold`, `wall`.

**To recolor:** pull bars is `steel_brushed`, frame is `metal_black`, wall is `render_white`, glass is `glass_clear`. All materials: `steel_brushed`, `glass_clear`, `metal_black`, `render_white`.

**Guessed:** the width, and that both leaves open inwards.

**Checks:** `check_item.py` passes (23 parts, 2,700 triangles, 0.16 MB) and the viewer test passes. Reviews are in `reviews/`.
