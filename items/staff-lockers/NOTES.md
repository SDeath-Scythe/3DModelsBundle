# Staff lockers

Four pale green steel lockers side by side, with air slots, number plates and latches. Every door opens, with a shelf and a rail behind it.

- **Size:** 1.20 m wide, 0.52 m deep, 1.91 m high.
- **Origin:** on the floor, middle; the back is on y = 0.
- **Files:** `staff-lockers.glb`, `staff-lockers.html` (viewer), `staff-lockers.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_1` to `door_4` turn on their left edge.

**Parts:** `back`, `latch_*` (4), `latch_plate_*` (4), `leaf_*` (4), `leaf_rim_*` (4), `lock_*` (4), `number_*` (4), `plate_*` (4), `door_*` (4), `floor`, `hook_*_a` (4), `hook_*_b` (4), `plinth`, `rail_*` (4), `shelf_*` (4), `side_*` (5), `top`.

**To recolor:** doors is `steel_sage`. All materials: `steel_cream`, `metal_satin`, `steel_sage`, `shadow_dark`.

**Guessed:** all of it.

**Checks:** `check_item.py` passes (53 parts, 7,622 triangles, 0.28 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The doors sit inside the front edge and the shelves reach the side walls.
