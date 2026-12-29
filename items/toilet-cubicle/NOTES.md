# Toilet cubicle

One toilet cubicle: a side panel, a door with a lock that turns red or green, and steel feet. Put them side by side to make a row.

- **Size:** 1.22 m wide, 1.54 m deep, 2.04 m high.
- **Origin:** on the floor, middle of the back edge; the back is on y = 0 and it comes forward into the room. The front stands 1.50 m out, the door faces the front, and the right hand panel belongs to the next one. The last in a row needs a wall on its left.
- **Files:** `toilet-cubicle.glb`, `toilet-cubicle.html` (viewer), `toilet-cubicle.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door` opens inward.

**Parts:** `coat_hook`, `door_a`, `door_b`, `door_core`, `hinge_*` (2), `hook_plate`, `lock_knob`, `lock_mark`, `lock_ring_inside`, `lock_ring_outside`, `pull`, `door_leaf`, `foot_back`, `foot_clamp_back`, `foot_clamp_front_left`, `foot_clamp_front_right`, `foot_front_left`, `foot_front_right`, `foot_plate_back`, `foot_plate_front_left`, `foot_plate_front_right`, `front_left_a`, `front_left_b`, `front_left_core`, `front_right_a`, `front_right_b`, `front_right_core`, `head_rail`, `holder_arm`, `holder_plate`, `paper_roll`, `side_a`, `side_b`, `side_core`, `wall_bracket`.

**To recolor:** panels is `laminate_walnut`. All materials: `metal_satin`, `laminate_walnut`, `laminate_edge`, `lock_green`, `paper_white`.

**Guessed:** the whole piece. No photo shows one. The toilet itself is not part of it.

**Checks:** `check_item.py` passes (35 parts, 8,072 triangles, 0.52 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hinges sit on the door and the panel.
