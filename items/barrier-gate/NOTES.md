# Car park barrier

An orange cabinet with a red and white arm that lifts to let cars in, and a post where the arm rests.

- **Size:** 3.71 m wide, 0.51 m deep, 1.05 m high.
- **Origin:** on the floor in the middle of the item. The arm reaches to the left.
- **Files:** `barrier-gate.glb`, `barrier-gate.html` (viewer), `barrier-gate.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `arm` turns up 86 degrees.

**Parts:** `arm_clamp`, `arm_core`, `arm_end_cap`, `arm_light_*` (3), `arm_light_ring_*` (3), `arm_soft_edge`, `arm_tube`, `clamp_bolts`, `counterweight`, `shaft`, `arm`, `cabinet`, `cabinet_door`, `cabinet_lid`, `cabinet_plinth`, `door_lock`, `door_vents`, `footing`, `name_plate`, `name_plate_text`, `rest_bolts`, `rest_foot`, `rest_fork`, `rest_post`, `shaft_ring`.

**To recolor:** cabinet is `metal_orange`. stripes is `paint_red`. All materials: `metal_charcoal`, `rubber_black`, `light_red`, `paint_white`, `paint_red`, `metal_silver`, `metal_orange`, `concrete_light`.

**Guessed:** the whole piece.

**Checks:** `check_item.py` passes (28 parts, 9,587 triangles, 0.33 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The three red lamps sit in the middle of white stripes, and the arm rests on its post.
