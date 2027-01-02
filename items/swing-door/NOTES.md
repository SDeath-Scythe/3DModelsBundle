# Kitchen swing door

A pale grey kitchen door with a round window, steel kick plates and a push plate. It has no handle and swings both ways.

- **Size:** 1.03 m wide, 0.15 m deep, 2.12 m high.
- **Origin:** on the floor in the middle of the frame, half way through a 12 cm wall. It fits `wall-door`.
- **Files:** `swing-door.glb`, `swing-door.html` (viewer), `swing-door.blend`, `scripts/build.py`, `renders/`.
- **Moving parts:** `door_leaf` turns both ways on pins in the floor and the frame.

**Parts:** `bumper_back`, `bumper_front`, `kick_plate_back`, `kick_plate_front`, `leaf`, `leaf_edge_bottom`, `leaf_edge_free`, `leaf_edge_hinge`, `leaf_edge_top`, `pin_floor`, `pin_top`, `push_plate_back`, `push_plate_front`, `window_glass`, `window_ring_back`, `window_ring_front`, `door_leaf`, `frame_head`, `frame_jamb_left`, `frame_jamb_right`, `trim_back_head`, `trim_back_left`, `trim_back_right`, `trim_front_head`, `trim_front_left`, `trim_front_right`.

**To recolor:** leaf is `laminate_blue_grey`. All materials: `rubber_edge`, `steel_brushed`, `laminate_blue_grey`, `metal_satin`, `glass_clear`.

**Guessed:** all of it; the photos show no kitchen.

**Checks:** `check_item.py` passes (25 parts, 6,436 triangles, 0.23 MB) and the viewer test passes. Reviews are in `reviews/`.

**Changed after review:** The hinge side stands clear of the frame, so the door turns both ways without touching it. The two bumpers no longer run past the leaf's edge.
