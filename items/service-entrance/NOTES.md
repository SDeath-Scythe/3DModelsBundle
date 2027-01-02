# Service entrance

A dark granite wall for the ground floor, 1.20 x 3.40 m, with a steel staff door, a small canopy and a lamp. It takes the place of a `granite-wall`.

- **Size:** 1.20 m wide, 0.95 m deep, 3.40 m high.
- **Origin:** on the ground floor's level, middle; the stone face is on y = 0.
- **Files:** `service-entrance.glb`, `service-entrance.html` (viewer), `service-entrance.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_leaf` opens outwards.

**Parts:** `backing`, `canopy`, `canopy_foot_left`, `canopy_foot_right`, `canopy_rod_left`, `canopy_rod_right`, `canopy_rose_left`, `canopy_rose_right`, `hinge_*` (3), `kick_plate`, `leaf`, `leaf_core`, `lock`, `lock_plate`, `pull`, `door_leaf`, `frame_head`, `frame_left`, `frame_right`, `lamp_base`, `lamp_glass`, `sill`, `slab_*` (8), `stop_head`, `stop_left`, `stop_right`.

**To recolor:** door is `paint_steel_grey`. All materials: `metal_dark`, `metal_bronze`, `metal_satin`, `paint_steel_grey`, `paint_steel_dark`, `lamp_glass`, `granite_dark`.

**Guessed:** all of it; the photos show only the front of the hotel.

**Checks:** `check_item.py` passes (34 parts, 5,128 triangles, 0.46 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The door now opens outwards over the landing, so it can't meet the inner door behind it. The canopy touches the stone, and its rods end in small feet.
