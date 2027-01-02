# Arched door wall

Inside wall section with a white double glass door in an arch, fixed glass beside and above it.

- **Size:** 2.40 m wide, 0.15 m deep, 3.90 m high.
- **Origin:** foot of the wall, middle; the room face is y = 0 and the wall goes back from it. Sections stand side by side every 2.40 m.
- **Files:** `arched-door-wall.glb`, `arched-door-wall.html` (viewer), `arched-door-wall.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** Open the doors.

**Parts:** `bar_cross`, `door_left`, `door_right`, `frame`, `handle_left_back`, `handle_left_front`, `handle_right_back`, `handle_right_front`, `hinge_left_*` (3), `hinge_right_*` (3), `leaf_glass_left`, `leaf_glass_right`, `leaf_left`, `leaf_right`, `post_left`, `post_right`, `rose_left_back`, `rose_left_front`, `rose_right_back`, `rose_right_front`, `side_foot_left`, `side_foot_right`, `side_glass_left`, `side_glass_right`, `surround`, `top_glass`, `wall`.

**To recolor:** frame is `frame_white`, limewash is `limewash_grey`. All materials: `frame_white`, `steel_brushed`, `glass_clear`, `plaster_white`, `limewash_grey`.

**Guessed:** the handles and the hinges.

**Checks:** `check_item.py` passes (29 parts, 6,300 triangles, 0.33 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** the hinges sit on the line the leaves turn on, and both leaves open into the room without touching.
